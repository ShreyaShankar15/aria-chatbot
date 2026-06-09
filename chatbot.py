from groq import Groq
from rich.console import Console
from rich.markdown import Markdown
from rich.panel import Panel

import os
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))
console = Console()

# this is the personality of your chatbot
SYSTEM_PROMPT = """You are Aria, a smart and friendly AI assistant. 
You are helpful, concise, and occasionally witty. 
You were built by a CSE student learning AI development."""

conversation_history = []
def chat(user_input):
    conversation_history.append({
        "role": "user",
        "content": user_input
    })

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "system", "content": SYSTEM_PROMPT}] + conversation_history
    )

    reply = response.choices[0].message.content

    conversation_history.append({
        "role": "assistant",
        "content": reply
    })

    return reply

def main():
    console.print(Panel.fit(
        "[bold cyan]Aria AI Chatbot[/bold cyan]\n[dim]powered by Groq + LLaMA 3.1[/dim]\n[dim]type 'exit' to quit[/dim]",
        border_style="cyan"
    ))

    while True:
        user_input = console.input("\n[bold green]You:[/bold green] ")

        if user_input.lower() in ["exit", "quit", "bye"]:
            console.print("\n[bold cyan]Aria:[/bold cyan] Bye! Happy coding 🚀")
            break

        if not user_input.strip():
            continue

        with console.status("[dim]Aria is thinking...[/dim]"):
            reply = chat(user_input)

        console.print(f"\n[bold cyan]Aria:[/bold cyan]")
        console.print(Markdown(reply))

if __name__ == "__main__":
    main()