function TimestampButton({

    timestamp,

    playerRef

}){


    function convertTime(time){


        const parts =
        time.split(":");


        let seconds = 0;



        if(parts.length === 2){


            seconds =
            Number(parts[0]) * 60
            +
            Number(parts[1]);


        }


        return seconds;

    }




    function jumpToVideo(){


        if(!playerRef.current)
            return;



        const startTime =
        timestamp
        .split("-")[0]
        .trim();



        const seconds =
        convertTime(startTime);



        playerRef.current.seekTo(
            seconds,
            true
        );


        playerRef.current.playVideo();


    }





    return (

        <button

        onClick={jumpToVideo}

        className="
        primary
        px-5
        py-2
        mt-3
        text-sm
        "

        >

            ▶ Jump to {timestamp}

        </button>

    )

}


export default TimestampButton;