import os
from datetime import timedelta

from django.conf import settings
from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand
from django.utils import timezone

from db import models
import Proyect_DSW.controllers.cifrado_AES as AES
import Proyect_DSW.controllers.hash as hasheo
import Proyect_DSW.controllers.keys as keysss


class Command(BaseCommand):
    help = 'Crea el usuario raíz de demostración cuando PRODUCTION=False.'

    def handle(self, *args, **options):
        if not settings.DEMO_MODE:
            self.stdout.write('PRODUCTION=True: omitiendo creación de usuario demo.')
            return

        nick = settings.DEMO_USER_NICK
        passwd = settings.DEMO_USER_PASSWORD

        AuthUser = get_user_model()
        if not AuthUser.objects.filter(username=nick).exists():
            AuthUser.objects.create_superuser(nick, f'{nick}@example.com', passwd)
            self.stdout.write(self.style.SUCCESS(f'Superusuario "{nick}" creado.'))

        if not models.User.objects.filter(nick=nick).exists():
            key_private = keysss.generar_llave_privada()
            key_public = keysss.convertir_llave_publica_bytes(
                keysss.generar_llave_publica(key_private)
            )
            caducidad = timezone.now() + timedelta(days=365)
            llave_aes = AES.generar_llave_aes(passwd)
            iv = os.urandom(16)
            cifrado = AES.cifrar(key_private, llave_aes, iv)
            passwd_cifrado = hasheo.password_hash(passwd)

            usuario = models.User.objects.create(
                full_name='Administrador Root',
                nick=nick,
                email=f'{nick}@example.com',
                passwd=passwd_cifrado,
            )
            models.Keys.objects.create(
                user=usuario,
                private_key_file=cifrado,
                public_key_file=key_public,
                iv=iv,
                caducidad=caducidad,
            )
            self.stdout.write(self.style.SUCCESS(f'Usuario demo "{nick}" creado con llaves ECDSA.'))
        else:
            usuario = models.User.objects.get(nick=nick)
            models.Keys.objects.filter(user=usuario).update(
                caducidad=timezone.now() + timedelta(days=365)
            )
            self.stdout.write(f'Usuario demo "{nick}" ya existe (vigencia de llaves actualizada).')
