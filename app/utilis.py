import requests


def resumer_activite(description):

    prompt = f"""
    Résume cette activité technique
    en une phrase courte et professionnelle en francais.

    Activité :
    {description[:1500]}
    """

    try:

        response = requests.post(

            "http://localhost:11434/api/generate",

            json={
                "model": "mistral",
                "prompt": prompt,
                "stream": False
            }

        )

        data = response.json()

        return data["response"].strip()

    except Exception:

        return "Résumé indisponible."