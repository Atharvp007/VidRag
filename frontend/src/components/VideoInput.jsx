import {
    useState
} from "react";


import {
    useNavigate
} from "react-router-dom";


import {
    Sparkles
} from "lucide-react";



function VideoInput(){


    const [url,setUrl] = useState("");

    const [loading,setLoading] = useState(false);


    const navigate = useNavigate();




    function extractVideoId(url){


        try{


            const parsed =
            new URL(url);



            if(parsed.hostname.includes("youtube.com")){


                return parsed.searchParams.get("v");

            }



            if(parsed.hostname.includes("youtu.be")){


                return parsed.pathname.slice(1);

            }



        }
        catch(error){

            return null;

        }


        return null;

    }





    async function processVideo(){


        const videoId =
        extractVideoId(url);



        if(!videoId){

            alert(
                "Please enter valid YouTube URL"
            );

            return;

        }



        try{


            setLoading(true);



            const response =
            await fetch(
                "http://localhost:8000/youtube/process",
                {

                    method:"POST",

                    headers:{

                        "Content-Type":
                        "application/json"

                    },


                    body:JSON.stringify({

                        video_id:videoId

                    })

                }

            );



            if(!response.ok){

                throw new Error(
                    "Processing failed"
                );

            }



            await response.json();



            navigate(
                `/video/${videoId}`
            );


        }
        catch(error){


            console.log(error);


            alert(
                "Failed to process video"
            );


        }
        finally{


            setLoading(false);


        }


    }





    return (

        <section
        className="
        max-w-4xl
        mx-auto
        px-6
        pb-20
        "
        >


            <div
            className="
            card
            p-8
            "
            >



                <div
                className="
                flex
                items-center
                gap-3
                mb-5
                "
                >

                    <Sparkles
                    className="text-blue-400"
                    size={22}
                    />


                    <h2
                    className="
                    text-2xl
                    "
                    >

                        Analyze YouTube Video

                    </h2>


                </div>





                <div
                className="
                flex
                flex-col
                md:flex-row
                gap-4
                "
                >



                    <input

                    value={url}

                    onChange={
                        (e)=>
                        setUrl(e.target.value)
                    }

                    placeholder="Paste YouTube video URL..."

                    className="
                    flex-1
                    px-5
                    py-4
                    "

                    />





                    <button

                    onClick={processVideo}

                    disabled={loading}

                    className="
                    primary
                    px-8
                    py-4
                    "

                    >

                        {
                            loading
                            ?
                            "Processing..."
                            :
                            "Process Video"
                        }


                    </button>



                </div>


            </div>


        </section>

    )

}



export default VideoInput;