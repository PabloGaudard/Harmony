import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

class MailService:

    from_email = 'harmonyevonce@gmail.com'
    sender_name = 'Harmony'
    app_password = 'dilipfnezikqvsvz'
    # TODO: Save password in config

    @staticmethod
    def send_email(to_emails, subject, body, is_html=False):
        if isinstance(to_emails, str):
            to_emails = [to_emails]  # Convert to list if a single email is provided

        # Create the email headers
        msg = MIMEMultipart()
        msg['From'] = f'{MailService.sender_name} <{MailService.from_email}>'
        msg['To'] = ', '.join(to_emails)
        msg['Subject'] = subject

        # Attach the email body
        mime_type = 'html' if is_html else 'plain'
        msg.attach(MIMEText(body, mime_type))

        try:
            # Connect to the Gmail SMTP server and authenticate
            server = smtplib.SMTP('smtp.gmail.com', 587)
            server.starttls()  # Start TLS encryption
            server.login(MailService.from_email, MailService.app_password)

            # Send the email
            server.sendmail(MailService.from_email, to_emails, msg.as_string())
            server.close()

            print(f'Email sent to {", ".join(to_emails)}')
        except Exception as e:
            print(f'Failed to send email. Error: {str(e)}')

    @staticmethod
    def send_welcome_email(to_email):
        subject = 'Bem-vindo ao Harmony'
        link = 'https://harmony.evonce.com.br'
        
        body = f"""
        <html>
        <body>
            <div style="width: 100%; margin-bottom: 25px">
                <img src="{link}/logo.png" alt="Harmony Evonce Logo" style="width:180px;height:auto;"><br>
            </div>
            <p style="width: 100%">Bem-vindo ao Harmony! Estamos felizes em ter você conosco.</p>
            <p style="width: 100%">Use o seu email e os 6 primeiros dígitos do seu CPF para fazer login.</p>
            <a href="{link}/login">{link}</a>
        </body>
        </html>
        """
        
        MailService.send_email(to_email, subject, body, is_html=True)
    
    @staticmethod
    def send_scheduling_email(to_email, scheduling_link='https://harmony.evonce.com.br/'):
        subject = 'Participação obrigatória: Riscos Psicossociais Harmony'
        
        body = f"""
        <html>
        <body>
            <div style="width: 100%; margin-bottom: 25px">
            <img src="https://harmony.evonce.com.br/logo.png" alt="Harmony Evonce Logo" style="width:180px;height:auto;"><br>
            </div>
            <p style="width: 100%">Olá,</p>
            <p style="width: 100%">Como parte do nosso compromisso com a promoção de um ambiente de trabalho mais saudável e seguro, estamos iniciando a aplicação do Assessment de Riscos Psicossociais Harmony.</p>
            <p style="width: 100%">Essa iniciativa está alinhada às exigências legais previstas pela legislação trabalhista e pela NR-17, que exige o mapeamento de riscos psicossociais nos ambientes organizacionais.</p>
            <p style="width: 100%">Importante:</p>
            <ul>
            <li>Sua participação é obrigatória;</li>
            <li>As respostas são 100% sigilosas e tratadas conforme os princípios da Lei Geral de Proteção de Dados (LGPD);</li>
            <li>O questionário é breve e leva menos de 10 minutos para ser respondido.</li>
            </ul>
            <p style="width: 100%">Use o seu email e os 6 primeiros dígitos do seu CPF como senha para acessar o sistema.</p>
            <a href="{scheduling_link}">{scheduling_link}</a><br><br>
            <p style="width: 100%">Esse levantamento nos permitirá identificar fatores de risco emocional e relacional no ambiente de trabalho, orientando ações mais assertivas de cuidado, prevenção e bem-estar coletivo.</p>
            <p style="width: 100%">Contamos com sua colaboração!</p>
            <p style="width: 100%">Em caso de dúvidas, fique à vontade para nos procurar.</p>
            <p style="width: 100%">Atenciosamente,<br>Equipe Harmony</p>
        </body>
        </html>
        """
        
        MailService.send_email(to_email, subject, body, is_html=True)

    @staticmethod
    def send_account_activated_email(to_email, admin_name='RH'):
        subject = 'Cadastro concluído – já é possível cadastrar os colaboradores no Inventário Harmony'
        
        body = f"""
        <html>
        <body>
            <div style="width: 100%; margin-bottom: 25px">
            <img src="https://harmony.evonce.com.br/logo.png" alt="Harmony Evonce Logo" style="width:180px;height:auto;"><br>
            </div>
            <p style="width: 100%">Olá, {admin_name},</p>
            <p style="width: 100%">Tudo pronto!</p>
            <p style="width: 100%">O cadastro da sua empresa na plataforma do Inventário de Riscos Psicossociais Harmony foi finalizado com sucesso. A partir de agora, você já pode acessar o sistema para cadastrar os colaboradores que irão responder ao assessment.</p>
            <p style="width: 100%">📌 Próximos passos:</p>
            <ul>
                <li>Acesse o sistema através deste link: <a href="https://harmony.evonce.com.br/login">https://harmony.evonce.com.br</a></li>
                <li>Realize o cadastro dos colaboradores conforme as instruções.</li>
                <li>Após o cadastro, cada colaborador receberá um link individual para preenchimento do inventário.</li>
            </ul>
            <p style="width: 100%">📌 Lembrando que:</p>
            <ul>
                <li>O preenchimento do inventário é obrigatório, conforme a legislação trabalhista vigente (NR-17);</li>
                <li>Os dados são tratados com total sigilo e segurança, em conformidade com a LGPD;</li>
                <li>A ferramenta leva cerca de 10 minutos para ser preenchida.</li>
            </ul>
            <p style="width: 100%">Se precisar de ajuda com o sistema ou tiver qualquer dúvida sobre o processo, estamos à disposição para apoiar.</p>
            <p style="width: 100%">Vamos juntos promover ambientes mais saudáveis e humanos.</p>
        </body>
        </html>
        """
        
        MailService.send_email(to_email, subject, body, is_html=True)
    
    @staticmethod
    def send_mentored_assessment_email(to_email, mentored_name):
        subject = 'Assessment Harmony – Mapeamento de Riscos Psicossociais'
        
        body = f"""
        <html>
        <body>
            <div style="width: 100%; margin-bottom: 25px">
            <img src="https://harmony.evonce.com.br/logo.png" alt="Harmony Evonce Logo" style="width:180px;height:auto;"><br>
            </div>
            <p style="width: 100%">Olá, {mentored_name},</p>
            <p style="width: 100%">Como parte do nosso processo de mentoria em performance emocional executiva, quero te convidar a responder o Assessment Harmony, uma ferramenta que vai nos ajudar a entender, com mais clareza, como o seu ambiente de trabalho hoje está impactando seu equilíbrio emocional, sua motivação e sua energia para performar com autenticidade e saúde.</p>
            <p style="width: 100%">Esse mapeamento é uma ponte importante entre o que você vive no dia a dia profissional e os temas que vamos trabalhar juntos durante nossas sessões.</p>
            <p style="width: 100%">📌 Sobre o assessment:</p>
            <ul>
                <li>É 100% sigiloso e seguro, respeitando todos os princípios da LGPD;</li>
                <li>Leva menos de 10 minutos para ser respondido;</li>
                <li>Vai te ajudar a refletir sobre aspectos do seu trabalho que, muitas vezes, passam despercebidos, mas que impactam diretamente seu bem-estar e seus resultados.</li>
            </ul>
            <p style="width: 100%">Use o seu email e os 6 primeiros dígitos do seu CPF como senha para acessar o sistema.</p>
            <p style="width: 100%">👉 <a href="https://harmony.evonce.com.br/login">Clique aqui para iniciar o assessment</a></p>            
            <p style="width: 100%">Esse diagnóstico não substitui nenhuma percepção sua – ele amplia. A partir dele, conseguiremos identificar fatores de risco psicossocial no seu contexto atual, e com isso, traçar estratégias mais precisas para fortalecer sua autoliderança, foco, clareza emocional e segurança interna.</p>
            <p style="width: 100%">Caso surja qualquer dúvida, me avise. Estou aqui para caminhar ao seu lado com verdade, leveza e estratégia.</p>
            <p style="width: 100%">Com carinho,<br>Fernanda Daniel<br>Mentora de Lideranças e Performance Emocional</p>
        </body>
        </html>
        """
        
        MailService.send_email(to_email, subject, body, is_html=True)   