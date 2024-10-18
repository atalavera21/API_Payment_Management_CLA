import html

class MailSenderHelper:
    
    @staticmethod
    def format_html_mail_body(title:str, body_title:str, data:str) -> str:
        try:
            html_template = f"""
                <!DOCTYPE html>
                <html lang="es">
                    <head>
                        <meta charset="UTF-8">
                        <meta name="viewport" content="width=device-width, initial-scale=1.0">
                        <title>{title}</title>
                        <style>
                            body {{
                                font-family: Arial, sans-serif;
                                margin: 0;
                                padding: 0;
                                background-color: #f4f4f4;
                            }}
                            .container {{
                                max-width: 800px;
                                margin: 20px auto;
                                background-color: #ffffff;
                                border-radius: 15px;
                                box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
                                padding: 15px;
                            }}
                            .header {{
                                text-align: center;
                                margin-bottom: 15px;
                            }}
                            .header h1 {{
                                color: #003366;
                                font-size: 20px;
                                margin: 0;
                            }}
                            .content {{
                                background-color: #f0f0f5;
                                padding: 10px;
                                border-radius: 12px;
                                overflow-x: auto;
                            }}
                            .content h2 {{
                                font-size: 16px;
                                color: #003366;
                                margin-bottom: 8px;
                            }}
                            .footer {{
                                text-align: left;
                                font-size: 12px;
                                color: #666666;
                            }}
                            .logo {{
                                text-align: right;
                                margin-top: 15px;
                            }}
                            .footer-container {{
                                display: flex;
                                justify-content: space-between;
                                align-items: center;
                                margin-top: 20px;
                            }}
                        </style>
                    </head>

                    <body>
                        <div class="container">
                            <div class="header">
                                <h1>{body_title}</h1>
                                {data}
                            </div>
                            <table style="width:auto; margin-top: 15px;">
                                <tbody>
                                    <tr>
                                        <td style="padding:0 2px 0 0;">
                                            <img src="https://media-exp1.licdn.com/dms/image/C4E0BAQGqzShXanH78w/company-logo_200_200/0/1648818855944?e=2147483647&amp;v=beta&amp;t=KvnR6k37j8_31UH0sgBU5q56cnTtkPZlGnY7zXnak1g" style="padding-right:2px; width: 75px; " />
                                        </td>
                                        <td style="border-left:3px solid #336699;padding:0 0 0 4px; text-align: left;">
                                            <div style="font-size:11px;color:#336699;line-height:11px;padding-left:4px;">
                                                <div style="font-size:1.5em;">
                                                    <span style="font-weight:bold; text-transform: uppercase;">Agente de CLA Transferencia Interbancaria</span>
                                                </div>
                                                <div style="font-weight:bold; font-size:1.1em; margin-top:7px;">
                                                    Proyectos de Tecnologías de la Información
                                                </div>
                                                <div style="margin-top:5px;">
                                                    Jr. Junín N° 129
                                                </div>
                                                <div style="font-weight:bold; margin-top:5px;">
                                                    <span>E-mail:</span> <a href="mailto:produccionti@cajalosandes.pe">infra@cajalosandes.pe</a>
                                                </div>
                                            </div>
                                        </td>
                                    </tr>
                                </tbody>
                            </table>
                        </div>
                    </body>
                </html>
            """

            # return html.escape(html_template.format(title=title, body_title=body_title, data=data)) 
            return html.escape(html_template)
        except Exception as ex:
            print(ex)