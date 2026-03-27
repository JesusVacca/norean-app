import qrcode
import io
from PIL import Image, ImageDraw, ImageFont
from django.http import HttpResponse


class QRCodeHelper:
    @staticmethod
    def generate_qrcode(data:str, as_http_response:bool = False, header_text:str = None):
        if not data:
            raise ValueError('QRCodeHelper.generate_qrcode needs data')
        qr = qrcode.QRCode(
            version=1,
            box_size=10,
            border=4,
        )
        qr.add_data(data)
        qr.make(fit=True)
        img = qr.make_image(fill_color="black", back_color="white").convert('RGB')

        if header_text:
            font = ImageFont.truetype('arial.ttf', size=25)
            # Medir texto con getbbox en Pillow >= 10
            bbox = font.getbbox(header_text)
            text_width = bbox[2] - bbox[0]
            text_height = bbox[3] - bbox[1]
            # Crear un canvas más alto para meter el texto
            new_width = max(img.width, text_width + 20)
            new_height = img.height + text_height + 20  # espacio extra para el texto
            new_img = Image.new("RGB", (new_width, new_height), "white")
            draw = ImageDraw.Draw(new_img)
            # Dibujar el texto centrado arriba
            text_x = (new_width - text_width) // 2
            draw.text((text_x, 5), header_text, font=font, fill="black")
            # Pegar el QR debajo del texto
            qr_x = (new_width - img.width) // 2
            new_img.paste(img, (qr_x, text_height + 10))
            img = new_img

        buffer = io.BytesIO()
        img.save(buffer, format='PNG')
        buffer.seek(0)
        if as_http_response:
            return HttpResponse(buffer, content_type='image/png')
        return buffer
