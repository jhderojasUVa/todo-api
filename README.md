# ToDo API

Example of a todo API with no libraries on Python with Poetry.

Follow the OPEN API specification.

## Before you install. Requeriments

* Python 3.10 or above.
* Poetry

## How to use it

1. Install poetry dependencies and create the env with `poetry install`
2. Run `poetry run python todo-api/main.py`

Alternately you can use `python todo-api/main.py`

It will run at port 8000. Check with

`http://localhost:8000/todos`

## ToDos

They are in a file called `todos.json` with this structure (there's two as a example).

```json
[
    {
        "id": UUID4,
        "task": String,
        "completed": Boolean
    },
    // ... more
]
```

Because on this example we don't want to add a database a file will be containing all of them.

The ID is a UUID4, that means that contains 32 hexadecimal characters and 4 hyphens.
 
## GET /todos

Returns all the ToDos from the file.

## POST /todos

Add a ToDo to the ToDos.

**Request**

The body must contain one field that must be an string.

```json
{
    "task": "Example of a task"
}
```

**Response**

Will respond the new ToDos with this format:

```json
{
    "success": true,
    "data": [
        // todos
    ]
}
```

**Error**

If the data is not valid (not a valid JSON):

```json
{
    "success": false,
    "error": "Invalid JSON format."
}
```

If you miss the `task` property:

```json
{
    "success": false,
    "error": "Task field is required."
}
```

## PUT /todos/uuid

Change a ToDo. 

**Request**

You can change the task or the completed by sending a body:

```json
{
    "task": "String of the task",
    "completed": true
}
```

You must send both attributes.

**Reponse**

```json
{
    "success": true,
    "data": [
        // todos
    ]
}
```

**Error**

If the UUID is not found:

```json
{
    "success": false,
    "error": "TODO not found."
}
```

If the URL is invalid:

```json
{
    "success": false,
    "error": "Invalid ID in URL."
}
```

If the URL is not well formed:

```json
{
    "success": false,
    "error": "Not Found."
}
```

## DELETE /todos/uuid

Will remove the ToDo with that UUID.

**Response**

If is properly deleted:

```json
{
    "success": true,
    "data": "TODO {UUID} deleted successfully."
}
```

**Errors**

If the UUID is not found:

```json
{
    "success": false,
    "error": "TODO not found."
}
```

If the URL is invalid:

```json
{
    "success": false,
    "error": "Invalid ID in URL."
}
```