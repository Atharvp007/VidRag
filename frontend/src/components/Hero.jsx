import {
    Sparkles,
    Brain,
    Clock3,
    MessageSquareText
} from "lucide-react";


function Hero(){


    return (

        <section
        className="
        pt-40
        pb-20
        px-6
        "
        >


            <div
            className="
            max-w-5xl
            mx-auto
            text-center
            "
            >



                {/* Small badge */}

                <div
                className="
                inline-flex
                items-center
                gap-2
                px-4
                py-2
                rounded-full
                glass
                text-sm
                text-blue-300
                mb-8
                "
                >

                    <Sparkles
                    size={16}
                    />

                    AI Powered Video Intelligence

                </div>





                {/* Heading */}


                <h1
                className="
                text-6xl
                md:text-7xl
                font-bold
                leading-tight
                gradient-text
                "
                >

                    Understand Any Video
                    <br/>
                    With AI


                </h1>





                <p
                className="
                mt-8
                max-w-3xl
                mx-auto
                text-lg
                text-slate-400
                "
                >

                    Upload a YouTube video, ask questions,
                    and get intelligent answers with exact
                    timestamps from the video.

                </p>





                {/* Feature cards */}


                <div
                className="
                grid
                grid-cols-1
                md:grid-cols-3
                gap-5
                mt-14
                "
                >


                    <FeatureCard

                    icon={<Brain size={22}/>}

                    title="AI Understanding"

                    text="Extract knowledge from long videos"

                    />



                    <FeatureCard

                    icon={<Clock3 size={22}/>}

                    title="Smart Timestamps"

                    text="Jump directly to important moments"

                    />



                    <FeatureCard

                    icon={<MessageSquareText size={22}/>}

                    title="Ask Anything"

                    text="Chat with your video content"

                    />


                </div>



            </div>


        </section>

    )

}





function FeatureCard({
    icon,
    title,
    text
}){


    return (

        <div
        className="
        card
        p-6
        text-left
        "
        >


            <div
            className="
            w-12
            h-12
            rounded-xl
            flex
            items-center
            justify-center
            bg-blue-500/10
            text-blue-400
            mb-5
            "
            >

                {icon}

            </div>




            <h3
            className="
            text-xl
            mb-2
            "
            >

                {title}

            </h3>



            <p>

                {text}

            </p>


        </div>

    )

}



export default Hero;