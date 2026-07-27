import YouTube from "react-youtube";


function VideoPlayer({

    videoId,

    playerRef

}){


    return (

        <div

        className="
        w-full
        rounded-3xl
        overflow-hidden
        "

        >

            <YouTube

            videoId={videoId}


            onReady={
                e=>
                playerRef.current=e.target
            }


            opts={{

                width:"100%",

                height:"500",

                playerVars:{

                    autoplay:0

                }

            }}

            />

        </div>

    )

}


export default VideoPlayer;