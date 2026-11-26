

"""
FastAPI supports GraphQL, and we can implement it.

The most common approach is using Strawberry GraphQL, which integrates nicely with FastAPI.

installation: python3 -m pip install "strawberry-graphql[fastapi]"
"""


import strawberry
from fastapi import FastAPI
from strawberry.fastapi import GraphQLRouter

# 1. Define GraphQL User type
@strawberry.type
class User:
    id: int
    name: str
    email: str



# 2. Sample data
users = [
    User(id=1, name="Samuel", email="samuel@example.com"),
    User(id=2, name="John", email="john@example.com"),
]



# 3. Define Queries
@strawberry.type
class Query:

    @strawberry.field
    def users(self) -> list[User]:
        return users

    @strawberry.field
    def user(self, id: int) -> User | None:
        return next(
            (user for user in users if user.id == id),
            None
        )


# 4. Define Mutations
@strawberry.type
class Mutation:

    @strawberry.mutation
    def create_user(
        self,
        name: str,
        email: str
    ) -> User:

        user = User(
            id=len(users) + 1,
            name=name,
            email=email
        )

        users.append(user)
        return user


# 5. Create GraphQL schema
schema = strawberry.Schema(
    query=Query,
    mutation=Mutation
)


# 6. Create GraphQL router
graphql_router = GraphQLRouter(schema)


# 7. Create FastAPI application
app = FastAPI()

app.include_router(
    graphql_router,
    prefix="/graphql"
)


"""
Run:
uvicorn graphql_api:app --reload --port 8001


Query:

Try this GraphQL query in your `/graphql` interface:

```
query {
  users {
    id
    name
    email
  }
}
```

To fetch a specific user:

```
query {
  user(id: 1) {
    id
    name
    email
  }
}
```

To fetch only names:

```
query {
  users {
    name
  }
}
```

**Try the second query first** to test your resolver and argument handling.
"""