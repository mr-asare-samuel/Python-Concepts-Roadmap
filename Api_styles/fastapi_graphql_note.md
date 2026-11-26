# **GraphQL with FastAPI and Strawberry**

These are study notes for your `Python-Concepts/Api_styles` project. They cover the fundamentals, how the technologies work together, and how to implement GraphQL properly in FastAPI.

# **1. What is GraphQL?**

**GraphQL** is a query language for APIs and a runtime for executing those queries.

It allows clients to request exactly the data they need from an API.

For example, imagine you have a user API that returns:

```
{
  "id": 1,
  "name": "Samuel",
  "email": "samuel@example.com",
  "age": 25,
  "country": "Ghana"
}
```

But you only need the user's name and email.

With REST, you might receive the entire response.

With GraphQL, you can request only what you need:

```
query {
    user(id: 1) {
        name
        email
    }
}
```

Response:

```
{
  "data": {
    "user": {
      "name": "Samuel",
      "email": "samuel@example.com"
    }
  }
}
```

**Key idea:** The client controls which fields it wants in the response.

# **2. GraphQL vs REST API**

| Feature          | REST                     | GraphQL               |
| ---------------- | ------------------------ | --------------------- |
| Endpoints        | Multiple                 | Usually one           |
| Data fetching    | Server defines response  | Client selects fields |
| Data structure   | Fixed                    | Flexible              |
| Read operations  | GET                      | Query                 |
| Write operations | POST, PUT, PATCH, DELETE | Mutation              |
| Documentation    | OpenAPI/Swagger          | GraphQL schema        |

Example REST endpoints:

```
GET    /users
GET    /users/1
POST   /users
PUT    /users/1
DELETE /users/1
```

GraphQL typically uses one endpoint:

```
/graphql
```

You perform different operations through that endpoint.

# **3. What is Strawberry?**

Strawberry GraphQL is a Python library that allows you to build GraphQL APIs using Python type annotations.

FastAPI does not implement GraphQL natively.

Instead, Strawberry provides the GraphQL functionality, while FastAPI handles the application and HTTP integration.

Think of their responsibilities this way:

**Client**

Sends GraphQL queries and mutations

**FastAPI**

Handles HTTP requests and routing

**Strawberry GraphQL**

Validates and executes GraphQL operations

**Resolvers**

Execute Python functions and retrieve data

**Database**

PostgreSQL, SQLite, etc.

# **4. Installing the dependencies**

Install Strawberry with FastAPI support:

```
python3 -m pip install "strawberry-graphql[fastapi]"
```

Install Uvicorn:

```
python3 -m pip install "uvicorn[standard]"
```

What each package does:

| Package              | Responsibility           |
| -------------------- | ------------------------ |
| `fastapi`            | Web framework            |
| `strawberry-graphql` | GraphQL implementation   |
| `uvicorn`            | ASGI server              |
| `graphql-core`       | GraphQL execution engine |

# **5. Understanding the important GraphQL concepts**

There are five important concepts you should understand.

## **A. Schema**

A **schema** defines what your GraphQL API can do.

It describes:

- Available data types.
- Available queries.
- Available mutations.
- Expected arguments and return values.

Example:

```
schema = strawberry.Schema(query=Query)
```

This creates a GraphQL schema using your `Query` class.

## **B. Types**

Types define the structure of your data.

In Strawberry, you use `@strawberry.type`.

```
import strawberry@strawberry.typeclass User:    id: int    name: str    email: str
```

This tells Strawberry that a `User` has three fields.

The decorator converts your Python class into a GraphQL object type.

GraphQL equivalent:

```
type User {
    id: Int!
    name: String!
    email: String!
}
```

The `!` means the field cannot be null.

## **C. Queries**

A **Query** is used to retrieve data.

In REST, this is similar to a GET request.

Example:

```
@strawberry.typeclass Query:    @strawberry.field    def users(self) -> list[User]:        return users
```

Let's understand the code:

- `@strawberry.type`: Defines a GraphQL type.
- `Query`: The root query type.
- `@strawberry.field`: Exposes a Python method as a GraphQL field.
- `users()`: The resolver function.
- `list[User]`: Returns a list of users.

GraphQL query:

```
query {
    users {
        id
        name
        email
    }
}
```

## **D. Resolvers**

A **resolver** is a Python function responsible for fetching or returning data for a GraphQL field.

Example:

```
@strawberry.fielddef user(self, id: int) -> User | None:    return next(        (user for user in users if user.id == id),        None    )
```

Here:

- `user` is the GraphQL field.
- `id` is the argument.
- The function searches for the matching user.
- It returns a `User` or `None`.

GraphQL query:

```
query {
    user(id: 1) {
        name
        email
    }
}
```

**Important:** Resolvers contain the logic that determines where your data comes from. They can retrieve data from lists, databases, external APIs, or other services.

## **E. Mutations**

A **Mutation** is used to modify data.

Think of REST POST, PUT, PATCH and DELETE operations.

For example, creating a user:

```
@strawberry.typeclass Mutation:    @strawberry.mutation    def create_user(        self,        name: str,        email: str    ) -> User:        user = User(            id=len(users) + 1,            name=name,            email=email        )        users.append(user)        return user
```

GraphQL mutation:

```
mutation {
    createUser(
        name: "Samuel"
        email: "samuel@example.com"
    ) {
        id
        name
        email
    }
}
```

Notice that Strawberry automatically converts Python's `create_user` into GraphQL's `createUser` by default.

# **6. Implementing GraphQL with FastAPI**

Let's put everything together.

Recommended project structure:

```
Api_styles/
│
├── graphql_api.py
├── requirements.txt
└── ...
```

Create `graphql_api.py`:

```
import strawberryfrom fastapi import FastAPIfrom strawberry.fastapi import GraphQLRouter# 1. Sample datausers = []# 2. Define GraphQL User type@strawberry.typeclass User:    id: int    name: str    email: str# 3. Define Queries@strawberry.typeclass Query:    @strawberry.field    def users(self) -> list[User]:        return users    @strawberry.field    def user(self, id: int) -> User | None:        return next(            (user for user in users if user.id == id),            None        )# 4. Define Mutations@strawberry.type
```

Run the application:

```
uvicorn graphql_api:app --reload --port 8001
```

Open:

`http://127.0.0.1:8001/graphql`

# **7. Testing your GraphQL API**

Try these operations in the GraphQL interface.

**Create a user**

```
mutation {
    createUser(
        name: "Samuel"
        email: "samuel@example.com"
    ) {
        id
        name
        email
    }
}
```

**Get all users**

```
query {
    users {
        id
        name
        email
    }
}
```

**Get one user**

```
query {
    user(id: 1) {
        name
        email
    }
}
```

**Request only the name**

```
query {
    users {
        name
    }
}
```

Remember: The sample data is stored in memory. It will reset when the application restarts.

# **8. GraphQL arguments and variables**

GraphQL supports arguments that allow you to pass dynamic values.

For example:

```
query {
    user(id: 1) {
        name
    }
}
```

You can also use variables.

```
query GetUser($userId: Int!) {
    user(id: $userId) {
        id
        name
        email
    }
}
```

Variables:

```
{
    "userId": 1
}
```

Why use variables?

- Reusable queries.
- Cleaner query structure.
- Easier integration with frontend applications.
- Better separation of query logic and data.

# **9. Handling errors**

GraphQL has its own error response structure.

In Strawberry, you can raise Python exceptions inside resolvers.

Example:

```
@strawberry.fielddef user(self, id: int) -> User:    user = next(        (user for user in users if user.id == id),        None    )    if user is None:        raise ValueError("User not found")    return user
```

GraphQL will return an error in its response.

Unlike REST, a GraphQL request can return HTTP 200 even when a GraphQL operation has errors. You should inspect the `errors` field in the response.

# **10. Connecting GraphQL to PostgreSQL**

In a real application, you won't store users in a Python list.

You will connect your resolvers to a database.

The architecture becomes:

**GraphQL Client**

**FastAPI + Strawberry**

**Query / Mutation Resolvers**

**SQLAlchemy ORM**

**PostgreSQL Database**

For example, your resolver could retrieve users from PostgreSQL:

```
@strawberry.fielddef users(self, info) -> list[User]:    db = info.context["db"]    return db.query(UserModel).all()
```

This is a conceptual example. In an actual project, you need to convert database models into Strawberry types and manage database sessions through FastAPI dependencies.

# **11. Important concepts to learn next**

| Concept        | What it does                     |
| -------------- | -------------------------------- |
| Object Types   | Define data structures           |
| Query          | Retrieve data                    |
| Mutation       | Modify data                      |
| Resolver       | Execute field logic              |
| Arguments      | Pass values to fields            |
| Variables      | Pass reusable query parameters   |
| Input Types    | Define mutation input structures |
| Enums          | Define predefined values         |
| Context        | Share request-level resources    |
| Authentication | Identify users                   |
| Authorization  | Control access                   |
| Relationships  | Retrieve related objects         |
| DataLoader     | Reduce repeated database queries |
| Subscriptions  | Receive real-time updates        |


# **12. Key takeaways**

Make sure you understand these distinctions:

- **FastAPI:** Handles the HTTP application and routing.
- **Strawberry:** Integrates GraphQL into Python.
- **Schema:** Defines your API's capabilities.
- **Types:** Define the shape of your data.
- **Query:** Reads data.
- **Mutation:** Changes data.
- **Resolver:** Executes the actual Python logic.
- **GraphQLRouter:** Connects Strawberry to FastAPI.

**Recommended learning order:** Master Queries and Resolvers first, then Mutations, then database integration. Don't rush into authentication before understanding these fundamentals.

## **Official documentation**

- [Strawberry GraphQL documentation](https://strawberry.rocks/docs?utm_source=chatgpt.com)
- [Strawberry with FastAPI](https://strawberry.rocks/docs/integrations/fastapi?utm_source=chatgpt.com)
- [GraphQL official learning guide](https://graphql.org/learn/?utm_source=chatgpt.com)
- [FastAPI documentation](https://fastapi.tiangolo.com/?utm_source=chatgpt.com)

My suggestion is to keep these notes in your `Python-Concepts/Api_styles` folder and implement each section yourself. Understanding why each component exists is more important than memorizing the code.