# AutoGen HR Assistant Agent

My first agent built with the **AutoGen** framework. It creates an `AssistantAgent` with the system message `"You are an HR assistant."` and asks it to write a 5-line job description for a **Junior Python Developer**.

## Tech Stack

- Python 3.10+
- AutoGen (`autogen-agentchat`, `autogen-ext[openai]`)
- OpenAI `gpt-4o-mini`
- `python-dotenv` (loads the API key from `.env`)

## Project Structure

```
Autogen_Practice1/
├── venv/
├── .env               # OPENAI_API_KEY (not committed)
├── HR_Assistant.py    # the agent script
├── requirements.txt
└── README.md
```

## Setup

1. Create and activate a virtual environment:

   ```powershell
   python -m venv venv
   venv\Scripts\Activate.ps1        # Windows
   source venv/bin/activate         # macOS / Linux
   ```

2. Install the dependencies:

   ```powershell
   pip install -r requirements.txt
   ```

3. Create a `.env` file in the project folder:

   ```
   OPENAI_API_KEY=sk-your-key-here
   ```

## Run

```powershell
python HR_Assistant.py
```

## How It Works

1. `load_dotenv()` reads the API key from `.env`, so the key is never hard-coded.
2. `OpenAIChatCompletionClient` connects to the `gpt-4o-mini` model.
3. `AssistantAgent` is created with the name `hr_assistant` and the system message `"You are an HR assistant."`.
4. The task says exactly what "5 lines" means: a job title line, then 5 numbered bullet points with one sentence each, and no intro or closing text.
5. AutoGen is built on asyncio, so the code runs inside `async def main()`, which is started by `asyncio.run(main())`.
6. `Console(agent.run_stream(...))` prints each message in the conversation as it arrives: first the task (`user`), then the reply (`hr_assistant`).
7. The model client is closed in a `finally` block so the script doesn't hang.

## Sample Output

```
---------- TextMessage (user) ----------
Write a job description for a Junior Python Developer. Start with the job title on its own line, then give exactly 5 numbered bullet points, one short sentence each. No intro, no closing text.
---------- TextMessage (hr_assistant) ----------
Junior Python Developer

1. Collaborate with the development team to design, develop, and maintain software applications using Python.
2. Write clean and efficient code while adhering to coding standards and best practices.
3. Assist in troubleshooting and debugging applications to enhance performance and user experience.
4. Participate in code reviews to provide and receive constructive feedback.
5. Stay updated with the latest industry trends and Python developments to improve skills.
```

## What I Learned

- **Be specific in the task:** "5 lines" could mean bullets, sentences or sections, so the task text spells out the format.
- **The system message shapes the reply:** the same request comes back differently with "You are a recruiter." (more of a sales pitch) or "You are a lawyer." (formal, focused on compliance).
- **The async pattern:** `await` only works inside an `async def` function, and `asyncio.run()` starts the event loop that runs it.
- **`run_stream()` vs `run()`:** `run_stream()` sends out each message as it happens, for `Console` to print; `run()` returns the finished conversation all at once.
