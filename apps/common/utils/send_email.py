from django.core.mail import EmailMultiAlternatives


class SendEmail:
    @staticmethod
    def send_html_email(subject, to_emails, from_email='institucioneducativanoreancesa@gmail.com', report_id=None, redirect=None, simulate=True):
        print(redirect)
        text_body = f"Se ha creado el reporte correctamente (ID: {report_id})"
        html_body = f"""
        <html>
            <body style="font-family: Arial, sans-serif; background-color: #f9f9f9; padding: 20px;">
                <div style="max-width: 600px; margin: auto; background: white; border-radius: 10px; box-shadow: 0 2px 5px rgba(0,0,0,0.1); padding: 25px;">
                    <h2 style="color: #2c3e50;">✅ Reporte creado correctamente</h2>
                    <p style="font-size: 16px; color: #333;">
                        Estimado usuario,<br><br>
                        Se ha creado su reporte correctamente en el sistema.
                    </p>
                    <p style="font-size: 15px; color: #555;">
                        <strong>ID del reporte:</strong> {report_id or "No disponible"}
                    </p>
                    <div style="margin-top: 20px; text-align: center;">
                        <a href="{redirect}"
                           style="background-color: #007bff; color: white; padding: 10px 20px; border-radius: 6px; text-decoration: none; font-weight: bold;">
                           Ver reporte
                        </a>
                    </div>
                    <p style="margin-top: 30px; font-size: 12px; color: #888;">
                        Este es un mensaje automático. Por favor no responda a este correo.
                    </p>
                </div>
            </body>
        </html>
        """

        if simulate:
            print("📧 Simulación de correo HTML activada:")
            print(f"To: {to_emails}")
            print(f"Subject: {subject}")
            print(html_body)
            return True
        try:
            email = EmailMultiAlternatives(
                subject=subject,
                body=text_body,
                from_email=from_email,
                to=to_emails,
            )
            email.attach_alternative(html_body, "text/html")
            email.send()
            print("✅ Correo HTML enviado correctamente")
            return True
        except Exception as e:
            print("⚠️ Error al enviar el correo HTML:", e)
            return False
