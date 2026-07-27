import {
    useParams
} from "react-router-dom";


import {
    useRef
} from "react";


import Navbar from "../components/Navbar";

import VideoPlayer from "../components/VideoPlayer";

import ChatBox from "../components/ChatBox";



function VideoPage(){


    const {
        videoId
    } = useParams();



    const playerRef =
    useRef(null);



    return (

        <>

        <Navbar />


        <main

        className="
        pt-28
        px-6
        h-screen
        "

        >


            <div

            className="
            max-w-7xl
            mx-auto
            grid
            grid-cols-1
            lg:grid-cols-12
            gap-6
            h-[calc(100vh-120px)]
            "

            >



                {/* Video Section */}


                <section

                className="
                lg:col-span-7
                flex
                items-start
                "

                >


                    <VideoPlayer

                    videoId={videoId}

                    playerRef={playerRef}

                    />


                </section>





                {/* Chat Section */}


                <section

                className="
                lg:col-span-5
                card
                p-5
                flex
                flex-col
                "

                >


                    <div

                    className="
                    mb-5
                    "

                    >

                        <h2
                        className="
                        text-2xl
                        "
                        >

                            VidRAG Assistant

                        </h2>


                        <p>

                            Ask anything about this video

                        </p>


                    </div>




                    <ChatBox

                    videoId={videoId}

                    playerRef={playerRef}

                    />


                </section>



            </div>


        </main>


        </>

    )

}



export default VideoPage;