from fastapi import FastAPI, HTTPException,status
from dotenv import load_dotenv
from datetime import datetime, timezone
from app.models.contact import FormSubmission
from app.config.database import users_collection



load_dotenv()

app = FastAPI()

@app.get("/")
def root():
    return "Welcome to fastapi"

        
@app.post("/api/contact")
async def submit_form(contact: FormSubmission):
    try:
        # Check for existing submission with SAME email OR SAME phone
        # aab yaha sa query chali gi koi 1 find karo 
        # query ka mtlb koi koi specific field ko check karna
        existing_users = users_collection.find_one({
            "$and": [                
                {"email": contact.email},
                {"phone": contact.phone}
            ]
        })
        
        if existing_users:
            # Identify which field is duplicate
            if existing_users['email'] == contact.email:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail={
                        "success": False,
                        "message": f"Email '{contact.email}' has already submitted a form on {existing_users['submitted_at']}",
                        "field": "email"
                    }
                )
            else:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail={
                        "success": False,
                        "message": f"Phone number '{contact.phone}' has already submitted a form on {existing_users['submitted_at']}",
                        "field": "phone"
                    }
                )
        
        # If no duplicate, save the form
        db_record = {
            "name": contact.name,
            "email": contact.email,
            "phone": contact.phone,
            "message": contact.message,
            "submitted_at": datetime.now(timezone.utc)
        }
        
        result = users_collection.insert_one(db_record)
        
        return {
            "success": True,
            "message": "Form submitted successfully",
            "submission_id": str(result.inserted_id)
        }
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )
    
