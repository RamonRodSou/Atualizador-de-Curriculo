from openai_client import client

def gerar_curriculo_otimizado(assistant_id, texto_curriculo):
    thread = client.beta.threads.create()

    prompt_usuario = f""":
{texto_curriculo}
"""

    client.beta.threads.messages.create(
        thread_id=thread.id,
        role="user",
        content=prompt_usuario,
    )

    run = client.beta.threads.runs.create_and_poll(
        thread_id=thread.id,
        assistant_id=assistant_id,
    )

    mensagens = client.beta.threads.messages.list(thread_id=thread.id)
    resposta = mensagens.data[0].content[0].text.value

    return resposta


