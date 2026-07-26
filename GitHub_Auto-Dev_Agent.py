import os
import subprocess
from langchain.agents import AgentExecutor, create_openai_tools_agent
from langchain_core.tools import tool
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_community.chat_models import ChatLiteLLM

# ---------------------------------------------------------
# 1. LANGCHAIN İÇİN GİTHUB VE DOSYA ARAÇLARI (TOOLS)
# ---------------------------------------------------------

@tool
def write_file(filepath: str, content: str) -> str:
    """Belirtilen dosya yoluna verilen kod veya metin içeriğini yazar."""
    try:
        os.makedirs(os.path.dirname(filepath), exist_ok=True) if os.path.dirname(filepath) else None
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content)
        return f"Dosya başarıyla oluşturuldu: {filepath}"
    except Exception as e:
        return f"Dosya yazma hatası: {str(e)}"

@tool
def git_commit_and_push(repo_url: str, commit_message: str, branch: str = "main") -> str:
    """Yerel dizindeki değişiklikleri commit edip hedef GitHub deposuna push eder."""
    try:
        subprocess.run(["git", "init"], check=True)
        subprocess.run(["git", "add", "."], check=True)
        subprocess.run(["git", "commit", "-m", commit_message], check=True)
        subprocess.run(["git", "branch", "-M", branch], check=True)
        
        # Remote Origin Ayarı
        subprocess.run(["git", "remote", "remove", "origin"], stderr=subprocess.DEVNULL)
        subprocess.run(["git", "remote", "add", "origin", repo_url], check=True)
        
        # GitHub Push
        result = subprocess.run(["git", "push", "-u", "origin", branch], capture_output=True, text=True)
        if result.returncode == 0:
            return "Proje başarıyla GitHub deposuna yüklendi!"
        else:
            return f"Push Hatası: {result.stderr}"
    except Exception as e:
        return f"Git işlemi başarısız: {str(e)}"

# ---------------------------------------------------------
# 2. LITELLM ENTEGRASYONU (Çoklu Model Desteği)
# ---------------------------------------------------------

# LiteLLM üzerinden istediğiniz modeli çağırabilirsiniz (GPT-4o, Claude, Ollama vb.)
llm = ChatLiteLLM(
    model="gpt-4o", # veya "claude-3-5-sonnet-20240620" veya "ollama/qwen2.5-coder"
    temperature=0.1
)

tools = [write_file, git_commit_and_push]

# ---------------------------------------------------------
# 3. AI AGENT PROMPT VE ZİNCİR KURULUMU
# ---------------------------------------------------------

prompt = ChatPromptTemplate.from_messages([
    ("system", (
        "Sen yazılım projeleri oluşturan ve GitHub'a yükleyen otonom bir AI Agent'sın.\n"
        "Görevin:\n"
        "1. İstenen uygulamanın kod dosyalarını ve detaylı bir `README.md` dosyasını `write_file` aracıyla oluştur.\n"
        "2. Kod tamamlandığında `git_commit_and_push` aracını kullanarak projeyi belirtilen GitHub reposuna yükle."
    )),
    MessagesPlaceholder(variable_name="chat_history", optional=True),
    ("human", "{input}"),
    MessagesPlaceholder(variable_name="agent_scratchpad"),
])

agent = create_openai_tools_agent(llm, tools, prompt)
agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True)

# ---------------------------------------------------------
# 4. AJANI ÇALIŞTIRMA (Örnek Görev)
# ---------------------------------------------------------
if __name__ == "__main__":
    task = (
        "Sayı tahmin oyunu içeren bir Python CLI uygulaması geliştir. "
        "Bir main.py, bir requirements.txt ve bir README.md oluştur. "
        "Ardından bu projeyi 'https://github.com/kullanici/sayi-tahmin-oyunu.git' reposuna push et."
    )
    # agent_executor.invoke({"input": task})