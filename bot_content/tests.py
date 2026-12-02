from django.test import TestCase
from bot_content.models import ShopTexts


# Create your tests here.
class ShopTextsTest(TestCase):
    async def test_get_texts(self):
        texts = await ShopTexts.aget_solo()

        self.assertIsInstance(texts, ShopTexts)