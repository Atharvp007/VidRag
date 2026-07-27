from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from services.youtube_service import validate_youtube_url
from services.pipeline_service import process_video



router = APIRouter(
    prefix="/youtube",
    tags=["YouTube"]
)



class YouTubeRequest(BaseModel):
    url: str





@router.post("/process")
def process_youtube(
    request: YouTubeRequest
):

    url = request.url



    # Validate YouTube URL

    if not validate_youtube_url(url):

        raise HTTPException(
            status_code=400,
            detail="Invalid YouTube URL"
        )




    # Complete pipeline:
    #
    # 1. Extract transcript
    # 2. Save raw transcript
    # 3. Clean transcript
    # 4. Save cleaned JSON
    # 5. Create chunks
    # 6. Save chunks JSON
    # 7. Generate embeddings
    # 8. Save embeddings
    # 9. Create FAISS index
    # 10. Save FAISS metadata



    result = process_video(
        url
    )




    return {

        "message": "Video processed successfully",


        "video_id": result["video_id"],



        "cleaned_file": result["cleaned_file"].replace(
            "\\",
            "/"
        ),



        "chunks_file": result["chunks_file"].replace(
            "\\",
            "/"
        ),



        "embedding_file": result["embedding_file"].replace(
            "\\",
            "/"
        ),



        "vector_store": {

            "index_file": result["vector_store"]["index_file"].replace(
                "\\",
                "/"
            ),


            "metadata_file": result["vector_store"]["metadata_file"].replace(
                "\\",
                "/"
            )

        }

    }