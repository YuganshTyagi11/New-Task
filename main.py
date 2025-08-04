import os
from fastapi import FastAPI, UploadFile, File, Form, HTTPException, Depends
from sqlalchemy.orm import Session
from database import SessionLocal, engine
import models, schemas
from fastapi.responses import JSONResponse
from sqlalchemy.exc import SQLAlchemyError
from fastapi.middleware.cors import CORSMiddleware

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title='KPA Form Data API')

app.add_middleware(
    CORSMiddleware,
    allow_origins=['*'],
    allow_credentials=True,
    allow_methods=['*'],
    allow_headers=['*'],
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

UPLOAD_DIR = os.path.join(os.getcwd(), 'uploads')
os.makedirs(UPLOAD_DIR, exist_ok=True)

@app.post('/form_data', response_model=schemas.FormDataResponse, status_code=201)
async def create_form_data(
    name: str = Form(...),
    description: str = Form(''),
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    if not name.strip():
        raise HTTPException(status_code=422, detail={'message': 'Name cannot be empty', 'code': 'invalid_name'})
    if file.filename == '':
        raise HTTPException(status_code=422, detail={'message': 'File required', 'code': 'no_file'})

    try:
        # Save file
        sanitized = os.path.basename(file.filename)
        file_path = os.path.join(UPLOAD_DIR, sanitized)
        with open(file_path, 'wb') as f:
            content = await file.read()
            f.write(content)

        # Create DB entry
        form = models.FormData(
            name=name,
            description=description,
            filename=sanitized,
            filepath=file_path
        )
        db.add(form)
        db.commit()
        db.refresh(form)
        return form
    except SQLAlchemyError as e:
        db.rollback()
        return JSONResponse(status_code=500, content={'detail': 'Database error', 'code': 'db_error'})
    except Exception as e:
        return JSONResponse(status_code=500, content={'detail': str(e), 'code': 'unknown'})

@app.get('/form_data/{form_id}', response_model=schemas.FormDataResponse)
def get_form_data(form_id: int, db: Session = Depends(get_db)):
    form = db.query(models.FormData).filter(models.FormData.id == form_id).first()
    if not form:
        raise HTTPException(status_code=404, detail={'message': 'Form data not found', 'code': 'not_found'})
    return form
