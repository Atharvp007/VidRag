import {
    Sparkles
} from "lucide-react";


function Navbar(){


    return (

        <nav
        className="
        fixed
        top-0
        left-0
        w-full
        z-50
        glass
        "
        >


            <div
            className="
            max-w-7xl
            mx-auto
            px-8
            py-5
            flex
            justify-between
            items-center
            "
            >


                {/* Logo */}

                <div
                className="
                flex
                items-center
                gap-4
                "
                >


                    <div
                    className="
                    w-11
                    h-11
                    rounded-2xl
                    flex
                    items-center
                    justify-center
                    bg-gradient-to-br
                    from-blue-500
                    to-indigo-500
                    shadow-lg
                    shadow-blue-500/30
                    "
                    >

                        <Sparkles
                        size={22}
                        />

                    </div>



                    <div>

                        <h1
                        className="
                        text-2xl
                        font-bold
                        gradient-text
                        "
                        >
                            VidRAG
                        </h1>


                        <p
                        className="
                        text-xs
                        text-slate-400
                        "
                        >
                            AI Video Knowledge Assistant
                        </p>


                    </div>


                </div>




                {/* Right section */}

                <div
                className="
                flex
                items-center
                gap-5
                "
                >


                    <div
                    className="
                    hidden
                    md:flex
                    items-center
                    gap-2
                    text-sm
                    text-slate-400
                    "
                    >

                        <span
                        className="
                        w-2
                        h-2
                        rounded-full
                        bg-green-400
                        animate-pulse
                        "
                        >

                        </span>


                        AI Online

                    </div>




                    <a
                    href="#"
                    className="
                    text-slate-300
                    hover:text-white
                    transition
                    text-sm
                    "
                    >

                        GitHub

                    </a>


                </div>


            </div>


        </nav>

    )

}



export default Navbar;