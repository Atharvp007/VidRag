import {
    useState
} from "react";


import ChatMessage from "./ChatMessage";

import AnswerCard from "./AnswerCard";



function ChatBox({

    videoId,

    playerRef

}){


    const [question,setQuestion]
    =
    useState("");



    const [messages,setMessages]
    =
    useState([]);



    const [answer,setAnswer]
    =
    useState(null);



    const [loading,setLoading]
    =
    useState(false);





    async function askQuestion(){


        if(!question.trim())
            return;



        const userQuestion =
        question;



        setMessages(prev=>[

            ...prev,

            {
                role:"user",
                text:userQuestion
            }

        ]);



        setQuestion("");



        try{


            setLoading(true);



            const response =
            await fetch(

                "http://localhost:8000/qa/ask",

                {

                method:"POST",

                headers:{

                    "Content-Type":
                    "application/json"

                },


                body:JSON.stringify({

                    video_id:videoId,

                    question:userQuestion

                })

                }

            );




            const data =
            await response.json();



            console.log(data);



            setAnswer(data);



            setMessages(prev=>[

                ...prev,

                {

                    role:"ai",

                    text:data.answer

                }

            ]);



        }

        catch(error){

            console.log(error);

        }


        finally{

            setLoading(false);

        }


    }





    return (

        <div

        className="
        flex
        flex-col
        h-full
        "

        >



            {/* Chat Messages */}

            <div

            className="
            flex-1
            overflow-y-auto
            space-y-5
            pr-2
            "

            >


            {
                messages.map(
                    (msg,index)=>(


                        <ChatMessage

                        key={index}

                        role={msg.role}

                        text={msg.text}

                        />


                    )
                )
            }



            {
                loading &&


                <ChatMessage

                role="ai"

                text="Thinking..."

                />


            }


            </div>





            {/* AI Full Response */}

            {
                answer &&


                <div

                className="
                mt-4
                max-h-[300px]
                overflow-y-auto
                "

                >


                    <AnswerCard

                    answer={answer}

                    playerRef={playerRef}

                    />


                </div>


            }







            {/* Input Box */}

            <div

            className="
            mt-4
            flex
            gap-3
            "

            >


                <input


                value={question}


                onChange={
                    e=>
                    setQuestion(
                        e.target.value
                    )
                }


                onKeyDown={
                    e=>{

                        if(e.key==="Enter")
                            askQuestion();

                    }
                }


                placeholder="
                Ask anything about this video...
                "


                className="
                flex-1
                px-4
                py-3
                "


                />





                <button

                onClick={askQuestion}

                className="
                primary
                px-6
                "

                >

                    Ask

                </button>


            </div>



        </div>

    )

}



export default ChatBox;