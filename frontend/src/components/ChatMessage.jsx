function ChatMessage({

    role,

    text

}){


    return (

        <div

        className={`
        
        flex
        
        ${
            role==="user"
            ?
            "justify-end"
            :
            "justify-start"
        }

        `}

        >


            <div

            className={`
            
            max-w-[85%]
            
            px-4
            
            py-3
            
            rounded-2xl
            
            ${
                role==="user"
                ?
                "bg-white text-black"
                :
                "glass"
            }

            `}

            >


                {text}


            </div>


        </div>

    )

}


export default ChatMessage;