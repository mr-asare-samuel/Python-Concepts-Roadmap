from fastapi import FastAPI
from pydantic import BaseModel, EmailStr

class User(BaseModel):
    name: str
    age: int
    email: str


user = User(
    name = "Samuel",
    age = 9,
    email = "sam@gmail.com"
)

print(user)


print("  ")

# serialization

class User(BaseModel):
    name: str
    age: int

user = User(name="Samuel", age=25)

#   To convert it into dict:
print(user.model_dump())

# To convert it into JSON:
print(user.model_dump_json())


value = 3;
value = "wewe"


"""

Two useful methods:
- model_dump(): Converts the model into a Python dictionary.
- model_dump_json(): Converts the model into a JSON string.

"""



"""app = FastAPI()

class User(BaseModel):
    name: str
    age: int
    email: EmailStr

@app.post("/users")
def create_user(user: User):
    return {
        "message": "User created successfully",
        "user": user
    }
    

   What happens when someone sends a request?
1. The client sends JSON data to /users.
2. FastAPI receives the request.
3. FastAPI uses Pydantic to validate the incoming data against the User model.
4. If valid, the data is passed to the create_user() function.
5. If invalid, FastAPI returns a validation error response, normally HTTP 422. 
    """


"""from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    database_url: str
    secret_key: str
    debug: bool = False

    model_config = SettingsConfigDict(
        env_file=".env"
    )

settings = Settings()

# Your .env file:
DATABASE_URL=postgresql://localhost/mydb
SECRET_KEY=my-secret-key
DEBUG=true




"""