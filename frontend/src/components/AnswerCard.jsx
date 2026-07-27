import TimestampButton from "./TimestampButton";



function AnswerCard({

    answer,

    playerRef

}){


    if(!answer)
        return null;




    return (

        <div

        className="
        card
        p-6
        rounded-2xl
        "

        >


            <div

            className="
            eyebrow
            "

            >

                AI RESPONSE

            </div>





            <h2

            className="
            text-2xl
            mt-4
            font-semibold
            "

            >

                Answer

            </h2>




            <p

            className="
            mt-3
            leading-relaxed
            "

            >

                {
                    answer.answer
                }

            </p>






            <h3

            className="
            mt-6
            text-lg
            font-semibold
            "

            >

                Timestamp

            </h3>




            {
                answer.timestamp &&


                <TimestampButton

                timestamp={
                    answer.timestamp
                }


                playerRef={
                    playerRef
                }


                />


            }







            <h3

            className="
            mt-6
            text-lg
            font-semibold
            "

            >

                Explanation

            </h3>



            <p

            className="
            mt-2
            "

            >

                {
                    answer.explanation
                }

            </p>







            <h3

            className="
            mt-6
            text-lg
            font-semibold
            "

            >

                Additional Information

            </h3>




            <p

            className="
            mt-2
            "

            >

                {
                    answer.additional_information
                }

            </p>



        </div>

    )

}



export default AnswerCard;