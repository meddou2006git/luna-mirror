import os
import openai

# Configuration de la clé API OpenAI (Assurez-vous de définir votre variable d'environnement)
openai.api_key = os.getenv("OPENAI_API_KEY")

# 1. Base de données de style (Vos 10 e-mails mémorisés)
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

--- EMAIL 3 ---
Bonjour,
Nous vous informons que la présentation de l’APD relative à la mise à niveau du CNC est programmée les 18 et 19 avril à Tiguend.
À cet effet, les représentants des directions DCPT et DCD sont priés de bien vouloir s’y présenter à 10h00.
Par ailleurs, nous vous serions reconnaissants de bien vouloir nous transmettre, en amont, la liste des représentants de chaque direction, afin de faciliter l’organisation logistique.
Cordialement,

--- EMAIL 4 ---
Bonjour,
Comme convenu lors de notre dernier point, je vous prie de trouver ci-joint le compte-rendu de la réunion concernant l'APD.
Par ailleurs, je reste à votre disposition pour toute modification avant sa transmission finale.
Cordialement,

--- EMAIL 5 ---
Bonjour,
Je vous transfére l'Avant Projet Détaillé de mise à niveau du Centre National de Conduite (CNC).
Option 1 : Mise à niveau et extension du Centre National de Conduite (CNC)
Option 3 : Solution hybride
Note : On est en phase de consolider les commentaires des différentes directions DEP (déjà reçu), DCD (déjà reçu) et DT (toujours en cours).
Cordialement,

--- EMAIL 6 ---
Bonjour,
Le Comité ad hoc, composé d’experts en télécommunications et en droit issus des Sociétés membres du WAPP, s’est réuni à Cotonou (Bénin) les 21 et 22 mai 2026 afin d’examiner les modalités de relance du projet de consortium régional de fibre optique et, notamment, le projet d’accord relatif à la mise à disposition et à la commercialisation de la fibre noire du WAPP.
À l’issue de cette réunion, il a été recommandé que chaque Société membre adresse au Secrétariat Général du WAPP une lettre d’engagement exprimant son intérêt à participer à cette initiative régionale et sa volonté de soutenir les démarches institutionnelles, juridiques, techniques et opérationnelles nécessaires à sa mise en œuvre...
Cordialement,

--- EMAIL 7 ---
Bonjour,
Dans le cadre du suivi du projet de mise à niveau du CNC et dans le souci d’en accélérer l’avancement, nous vous invitons à une réunion au cours de cette semaine afin de faire le point sur l’état d’avancement des APD.
Cordialement,

--- EMAIL 8 ---
Bonjour,
Veuillez trouvez ci-joint, le plan de téléinformation demandée.
Cordialement, 

--- EMAIL 9 ---
Bonjour,
Suite à la réunion de présentation de l’APD tenue le samedi 18/04/2026, deux actions ont été convenues avec échéance au mercredi 22/04/2026...
Cordialement,

--- EMAIL 10 ---
Bonjour,
Ci-joint, les données compressées des centres 43 et 44 pour l'année 2024.
En ce qui concerne un client HEXING avec 2 Tarifs, je vous propose MOULINS DU SAHEL : réf 44 MT 035, numéro compteur 105.
Cordialement,
"""

def generate_styled_email(prompt_bullet_points, previous_response_id=None):
    """
    Génère un e-mail en utilisant GPT-5.6 Luna, tout en appliquant 
    le cache de contexte pour optimiser les jetons (Valuemaxxing).
    """
    
    # Consigne système stricte analysée au préalable par GPT-5.6 Sol
    system_instruction = (
        "You are an AI specialized in mimicking the user's exact professional writing style. "
        "Based on the provided corpus, always start with 'Bonjour,', use clear and structured sentences, "
        "frequently employ transitions like 'À cet effet' or 'Par ailleurs' when appropriate, "
        "and systematically close with 'Cordialement,'. Write exclusively in French."
    )
    
    try:
        # Appel API avec les paramètres d'optimisation de la Build Week
        response = openai.ChatCompletion.create(
            model="gpt-5.6-luna", # Modèle rapide et économique de la newsletter
            messages=[
                {"role": "system", "content": system_instruction},
                {"role": "user", "content": f"Voici mon historique d'e-mails pour référence de style :\n{USER_EMAIL_CORPUS}"},
                {"role": "user", "content": f"Rédige un e-mail basé sur ces notes : {prompt_bullet_points}"}
            ],
            # Paramètres exclusifs de GPT-5.6 pour le cache de contexte
            reasoning={"context": "all_turns"}, 
            previous_response_id=previous_response_id
        )
        return response.choices[0].message['content'], response.get('id')
    except Exception as e:
        return f"Erreur lors de la génération : {str(e)}", None

# --- EXEMPLE D'EXÉCUTION ---
if __name__ == "__main__":
    print("--- Lancement du Luna Email Mirror ---")
    mes_notes = "Demander à la direction DT d'envoyer le rapport de la fibre noire avant jeudi matin pour le point de suivi."
    
    email_genere, resp_id = generate_styled_email(mes_notes)
    print("\n[E-mail Généré par l'IA] :\n")
    print(email_genere)
