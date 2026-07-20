import os
from openai import OpenAI
from google.colab import userdata # Import userdata

# 1. AUTHENTIFICATION DIRECTE
# It's recommended to load the API key from environment variables or a secrets manager.
# For Colab, you can use `from google.colab import userdata` and `userdata.get('OPENAI_API_KEY')`
# Add your OpenAI API key to Colab secrets (under the '🔑' icon on the left) and name it 'OPENAI_API_KEY'
OPENAI_API_KEY = userdata.get('OPENAI_API_KEY')
client = OpenAI(api_key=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)

# 2. BASE DE DONNÉES DE STYLE
USER_EMAIL_CORPUS = """
--- EMAIL 1 ---
Bonjour,
Nous vous confirmons la participation de deux représentant de la société.
Veuillez trouvez ci-joint, une lettre officielle de participation ainsi que les passeports de participants.
Cordialement,

--- EMAIL 2 ---
Bonjour,
La réunion d’aujourd’hui nous a permis d’examiner ensemble une partie des commentaires relatifs à l’APD. Toutefois, un travail de finalisation reste à effectuer.
À cet effet, il est recommandé que chaque direction finalise et transmette ses commentaires au plus tard au cours de la semaine prochaine, afin que nous puissions les transmettre à l’Ingénieur-Conseil.
Cordialement,

--- EMAIL 7 ---
Bonjour,
Dans le cadre du suivi du projet de mise à niveau du CNC et dans le souci d’en accélérer l’avancement, nous vous invitons à une réunion au cours de cette semaine afin de faire le point sur l’état d’avancement des APD.
Cordialement,
"""

# 3. FONCTION DE GÉNÉRATION (GPT-5.6 LUNA)
def generate_styled_email(prompt_bullet_points):
    system_instruction = (
        "You are an AI specialized in mimicking the user's exact professional writing style. "
        "Based on the provided corpus, always start with 'Bonjour,', use clear sentences, "
        "frequently employ transitions like 'À cet effet' or 'Par ailleurs' when appropriate, "
        "and systematically close with 'Cordialement,'. Write exclusively in French."
    )
    try:
        response = client.chat.completions.create(
            model="gpt-5.6-luna", # Note: 'gpt-5.6-luna' is a hypothetical model name. Use actual model names like 'gpt-3.5-turbo' or 'gpt-4'
            messages=[
                {"role": "system", "content": system_instruction},
                {"role": "user", "content": f"Voici mon historique d'e-mails :\n{USER_EMAIL_CORPUS}"},
                {"role": "user", "content": f"Rédige un e-mail basé sur ces notes : {prompt_bullet_points}"}
            ],
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Erreur lors de la génération : {str(e)}"

# 4. EXÉCUTION EN DIRECT (Parfait pour votre vidéo)
print("--- Lancement du Luna Email Mirror ---")
mes_notes = "Informer la direction DCD que nous avons bien reçu les données compressées du centre 43. Leur demander de transmettre les éléments manquants pour le centre 44 avant vendredi afin de finaliser l'état des lieux."

email_genere = generate_styled_email(mes_notes)
print("\n[E-mail Généré par l'IA] :\n")
print(email_genere)
