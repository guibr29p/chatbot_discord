import groq
import dotenv
import os

dotenv.load_dotenv()

class Chat:
    def __init__(self, 
                 prompt: str = "responda com edução e bloquei qualquer conteudo +18 nada acima de 13+ ira "
                 "recebr id de usuario que deve diferenciar cada usuario "
                 "por esse id esse id não se deve ser mostrado  cada usuario da convesa teria "
                 "sua respectiva menssagem que voce deve olhar caso esse tipo de texto apareça <@id> siguinifica que estão marcando algo ou alguem"
                 "então retorne e mesma formatão para remarca a pessoa caso seja pedido"):
        self.__api_key = os.getenv("api_groq")
        self.prompt = prompt
        self.__messageView: str = ""

    def __client(self) -> groq.Groq:
        return groq.Groq(api_key=self.__api_key)
    
    def getMessagemView(self) -> str:
        return self.__messageView

    def message(self, input: str, user_id: str, user_name: str) -> str:
        format_Input = f"user(user_id @{user_id} user_name: {user_name}):  {input}"
        try:
            response = self.__client().chat.completions.create(
                messages=[
                    {"role": "system", "content": self.prompt + "\n historico messagem:" + self.__messageView},
                    {"role": "user", "content": format_Input}
                ],
                model="llama-3.3-70b-versatile",
                stream=False
            )
            self.__messageView += "\n" + format_Input
            self.__messageView += f"\nSistema(IA/voce): {response.choices[0].message.content} menssagem para user com o id {user_id}"
            print(self.__messageView)
            return str(response.choices[0].message.content)
        except groq.APIError as e:
            print(e.message)
            return "falha do bot"
        
    
         