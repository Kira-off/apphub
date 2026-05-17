import os
from django.core.management.base import BaseCommand
from apps.models import AppItem

class Command(BaseCommand):
    help = 'Предзаполняет базу данных приложениями'

    def handle(self, *args, **kwargs):
        apps_data = [
            # СПИСОК А: с iframe
            {
                'name': 'YouTube',
                'slug': 'youtube',
                'aliases': 'ютуб,youtube,ютюб,ютубе,yt',
                'category': 'media',
                'embed_supported': False,
                'embed_url': '',
                'external_url': 'https://www.youtube.com',
                'order': 1
            },
            {
                'name': 'Яндекс.Карты',
                'slug': 'yandex-maps',
                'aliases': 'yandex maps,карты,maps,яндекс карты,yandex карты',
                'category': 'tools',
                'embed_supported': True,
                'embed_url': 'https://yandex.ru/map-widget/v1/?ll=37.617617%2C55.755814&z=10',
                'external_url': 'https://yandex.ru/maps/',
                'order': 2
            },
            {
                'name': 'Калькулятор',
                'slug': 'calculator',
                'aliases': 'calculator,calc,калк,считать',
                'category': 'tools',
                'embed_supported': True,
                'embed_url': '',
                'external_url': 'data:emoji/🧮',
                'order': 3
            },
            {
                'name': 'Погода',
                'slug': 'weather',
                'aliases': 'weather,погода,forecast',
                'category': 'tools',
                'embed_supported': True,
                'embed_url': '',
                'external_url': 'data:emoji/🌤️',
                'order': 4
            },
            {
                'name': 'Telegram Web',
                'slug': 'telegram',
                'aliases': 'телеграм,телега,tg,telegram,телеграмм',
                'category': 'messenger',
                'embed_supported': False,
                'embed_url': '',
                'external_url': 'https://web.telegram.org',
                'order': 5
            },
            # СПИСОК Б: без iframe
            {
                'name': 'WhatsApp Web',
                'slug': 'whatsapp',
                'aliases': 'вотсап,ватсап,whatsapp,wa,ватцап',
                'category': 'messenger',
                'embed_supported': False,
                'embed_url': '',
                'external_url': 'https://web.whatsapp.com',
                'order': 6
            },
            {
                'name': 'Discord',
                'slug': 'discord',
                'aliases': 'дискорд,discord,диск',
                'category': 'messenger',
                'embed_supported': False,
                'embed_url': '',
                'external_url': 'https://discord.com/app',
                'order': 7
            },
            {
                'name': 'Instagram',
                'slug': 'instagram',
                'aliases': 'инстаграм,инста,instagram,insta,ig',
                'category': 'social',
                'embed_supported': False,
                'embed_url': '',
                'external_url': 'https://www.instagram.com',
                'order': 8
            },
            {
                'name': 'TikTok',
                'slug': 'tiktok',
                'aliases': 'тикток,tiktok,тт,tt',
                'category': 'social',
                'embed_supported': False,
                'embed_url': '',
                'external_url': 'https://www.tiktok.com',
                'order': 9
            },
            {
                'name': 'ChatGPT',
                'slug': 'chatgpt',
                'aliases': 'чатжпт,чатгпт,chatgpt,гпт,gpt,openai,опенаи',
                'category': 'ai',
                'embed_supported': False,
                'embed_url': '',
                'external_url': 'https://chat.openai.com',
                'order': 10
            },
            {
                'name': 'Gemini',
                'slug': 'gemini',
                'aliases': 'джемини,gemini,гемини,bard,бард',
                'category': 'ai',
                'embed_supported': False,
                'embed_url': '',
                'external_url': 'https://gemini.google.com',
                'order': 11
            },
            {
                'name': 'Claude',
                'slug': 'claude',
                'aliases': 'клод,claude,клауд,антропик,anthropic',
                'category': 'ai',
                'embed_supported': False,
                'embed_url': '',
                'external_url': 'https://claude.ai',
                'order': 12
            },
            {
                'name': 'Кинопоиск',
                'slug': 'kinopoisk',
                'aliases': 'kinopoisk,кинопоиск,кп,kp',
                'category': 'media',
                'embed_supported': False,
                'embed_url': '',
                'external_url': 'https://www.kinopoisk.ru',
                'order': 13
            },
            {
                'name': 'Яндекс.Музыка',
                'slug': 'yandex-music',
                'aliases': 'yandex music,музыка,music,я.музыка,ямузыка',
                'category': 'media',
                'embed_supported': False,
                'embed_url': '',
                'external_url': 'https://music.yandex.ru',
                'order': 14
            },
            {
                'name': 'ВКонтакте',
                'slug': 'vk',
                'aliases': 'vk,вк,вконтакте,vkontakte,контакт',
                'category': 'social',
                'embed_supported': False,
                'embed_url': '',
                'external_url': 'https://vk.com',
                'order': 15
            },
            {
                'name': 'Zoom',
                'slug': 'zoom',
                'aliases': 'zoom,зум,звонки',
                'category': 'messenger',
                'embed_supported': False,
                'embed_url': '',
                'external_url': 'https://app.zoom.us',
                'order': 16
            },
            {
                'name': 'Иви',
                'slug': 'ivi',
                'aliases': 'ivi,иви,кино',
                'category': 'media',
                'embed_supported': False,
                'embed_url': '',
                'external_url': 'https://www.ivi.ru',
                'order': 17
            },
        ]

        created_count = 0
        for data in apps_data:
            obj, created = AppItem.objects.update_or_create(
                slug=data['slug'],
                defaults={
                    'name': data['name'],
                    'aliases': data['aliases'],
                    'category': data['category'],
                    'embed_supported': data['embed_supported'],
                    'embed_url': data['embed_url'],
                    'external_url': data['external_url'],
                    'order': data['order'],
                }
            )
            if created:
                created_count += 1
                self.stdout.write(self.style.SUCCESS(f'Создано приложение: {obj.name}'))
            else:
                self.stdout.write(f'Обновлено приложение: {obj.name}')

        self.stdout.write(self.style.SUCCESS(f'Завершено. Создано новых: {created_count}'))
