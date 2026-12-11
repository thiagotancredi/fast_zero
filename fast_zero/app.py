from http import HTTPStatus

from fastapi import FastAPI, HTTPException

from fast_zero.schemas import Message, UserDB, UserList, UserPublic, UserSchema

app = FastAPI()

# Banco de Dados Provisório

database = []


@app.get('/', response_model=Message)
def read_root():
    return {'message': 'Welcome to Fast Zero!'}


@app.post('/users/', status_code=HTTPStatus.CREATED, response_model=UserPublic)
def create_user(user: UserSchema):
    position_in_database = len(database)
    user_with_id = UserDB(**user.model_dump(), id=position_in_database + 1)
    database.append(user_with_id)
    user_created = database[position_in_database]
    return user_created


@app.get('/users/', response_model=UserList)
def list_users():
    return {'users': database}


@app.put('/users/{user_id}', response_model=UserPublic)
def update_user(user_id: int, user: UserSchema):
    if user_id < 1 or user_id > len(database):
        raise HTTPException(
            status_code=HTTPStatus.NOT_FOUND, detail='User not found'
        )

    position_in_database = user_id - 1
    user_with_id = UserDB(**user.model_dump(), id=user_id)
    database[position_in_database] = user_with_id
    return user_with_id


@app.delete('/users/{user_id}', status_code=HTTPStatus.NO_CONTENT)
def delete_user(user_id: int):
    if user_id < 1 or user_id > len(database):
        raise HTTPException(
            status_code=HTTPStatus.NOT_FOUND, detail='User not found'
        )

    position_in_database = user_id - 1
    del database[position_in_database]


@app.get('/users/{user_id}', response_model=UserPublic)
def get_user(user_id: int):
    if user_id < 1 or user_id > len(database):
        raise HTTPException(
            status_code=HTTPStatus.NOT_FOUND, detail='User not found'
        )

    position_in_database = user_id - 1
    user = database[position_in_database]
    return user
