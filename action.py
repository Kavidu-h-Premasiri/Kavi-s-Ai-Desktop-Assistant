import text_to_speech
import speech_to_text
import datetime
import webbrowser
import os

# Main function to handle user input
def Action(data):
    # Check if any voice input is detected
    if not data:
        print("No voice input")
        return "No voice input"

    user_data = data.lower()  # convert to lowercase for easier matching

    # Check different commands
    if "what is your name" in user_data or "what's your name" in user_data or "may i have your name" in user_data or "could you tell me your name" in user_data or "who are you" in user_data or "your name" in user_data or "who am i talking to" in user_data or "and you are" in user_data or "may i ask your name" in user_data or "could i know your name" in user_data or "may i know your name, please" in user_data or "would you mind telling me your name" in user_data or "hi i don't think we've met. what's your name" in user_data or "who do i have the pleasure of speaking with" in user_data or "name, please" in user_data or "what should i call you" in user_data or "what do people call you" in user_data or "how should i address you" in user_data or "and who might you be" in user_data:
        text_to_speech.text_to_speech("My name is Ai Kavidu H Premasiri")
        return "My name is Ai Kavidu H Premasiri"
    
    elif "open vs code" in user_data or "open visual studio code" in user_data:
         os.startfile(r"C:\Users\LENOVO\AppData\Local\Programs\Microsoft VS Code\Code.exe")
         return "Opening Visual studio code"
    
    elif "open youtube" in user_data:
         webbrowser.open("https://www.youtube.com")
         text_to_speech.text_to_speech("I opened youtube for you")
         return "I opened youtube for you"

    elif "hello" in user_data or "hey" in user_data or "hay" in user_data or "hey there" in user_data or "hi there" in user_data or "yo" in user_data or "hi hi" in user_data or "hay hay" in user_data or "what's up" in user_data:
        text_to_speech.text_to_speech("Hello, how can I help you?")
        return "Hello, how can I help you?"

    elif "what is the time now" in user_data or "what time is it" in user_data or "tell me the time" in user_data or "do you know the time" in user_data or "time please" in user_data or "what's the time" in user_data or "can you tell me the time" in user_data or "do you have the time" in user_data:
        # Properly format time as string
        current_time = datetime.datetime.now()
        Time = f"{current_time.hour} Hour {current_time.minute} Minute"
        text_to_speech.text_to_speech(Time)
        return Time

    elif "shutdown" in user_data or "shut down" in user_data:
        text_to_speech.text_to_speech("Ok sir, shutting down")
        return "Ok sir, shutting down"

    elif "play music" in user_data or "start music" in user_data or "play a song" in user_data or "play a track" in user_data or "turn on music" in user_data or "play tunes" in user_data or "put on some music" in user_data or "play my favorite song" in user_data or "can you play music" in user_data or "let's listen to music" in user_data or "play a playlist" in user_data or "play some tunes" in user_data:
        webbrowser.open("https://songhub.lk")
        text_to_speech.text_to_speech("songhub.com is now ready for you")
        return "songhub.com is now ready for you"

    elif "good morning" in user_data or "morning" in user_data or "hey, good morning" in user_data or "hi, good morning" in user_data or "morning there" in user_data:
        text_to_speech.text_to_speech("Hey, Good morning")
        return "Hey, Good morning"

    elif "good evening" in user_data or "evening" in user_data or "hi, good evening" in user_data or "hello, good evening" in user_data or "hey, good evening" in user_data or "evening there" in user_data or "greetings and good evening" in user_data:
        text_to_speech.text_to_speech("hey, good evening")
        return "hey, good evening"
    
    elif "good afternoon" in user_data or "afternoon" in user_data or   "hi, good afternoon" in user_data or "hello, good afternoon" in user_data or "hey, good afternoon" in user_data or "afternoon there" in user_data or "greetings and good afternoon" in user_data:
        text_to_speech.text_to_speech("hey, good afternoon")
        return "hey, good afternoon"

    elif "good night" in user_data or "night" in user_data or "hi, good night" in user_data or "hello, good night" in user_data or "hey, good night" in user_data or "night there" in user_data or "greetings and good night" in user_data:
        text_to_speech.text_to_speech("good night! sweet dreams")
        return "good night! sweet dreams"
    
    elif "what is your date of birth" in user_data or "when were you born" in user_data or "your date of birth" in user_data or "what's your date of birth" in user_data or "tell me your birth date" in user_data or "when is your birthday" in user_data or "birthday" in user_data or "dob" in user_data:
        text_to_speech.text_to_speech("29th August 2006")
        return "29th August 2006"

    elif "where are you" in user_data or "your location" in user_data or "where do you live" in user_data or "where is your home" in user_data or "can you tell me your location" in user_data or "where are you from" in user_data or "what is your location" in user_data or "current location" in user_data or "location" in user_data :
        text_to_speech.text_to_speech("I am based in Sri Lanka")
        return "I am based in Sri Lanka"

    elif "what are your technical skills" in user_data or "your technical skills" in user_data or "skills" in user_data or "what can you do" in user_data or "programming skills" in user_data or "what technologies do you know" in user_data or "tech stack" in user_data or "what languages do you know" in user_data or "what tools do you know" in user_data or "skills do you have" in user_data:
        text_to_speech.text_to_speech("I'm a full-stack enthusiast! I build interactive websites with HTML, CSS, and JavaScript, bring them to life using React, Node.js, and Express, manage data with SQL, MySQL, and MongoDB Atlas, and even deploy them on AWS. I also dabble in PHP when needed. Basically, if it involves coding, I'm in!")
        return "I'm a full-stack enthusiast! I build interactive websites with HTML, CSS, and JavaScript, bring them to life using React, Node.js, and Express, manage data with SQL, MySQL, and MongoDB Atlas, and even deploy them on AWS. I also dabble in PHP when needed. Basically, if it involves coding, I'm in!"

    elif "what tools do you use" in user_data or "which tools do you know" in user_data or "software tools" in user_data or "what development tools do you use" in user_data or "programming tools" in user_data or "ide" in user_data:
            text_to_speech.text_to_speech("I work with a variety of tools that make development smooth and fun! My toolkit includes VS Code for coding, GitHub for version control, NetBeans for Java projects, Android Studio for mobile apps, and XAMPP for web development. With these, I can build, manage, and deploy projects efficiently.")
            return "I work with a variety of tools that make development smooth and fun! My toolkit includes VS Code for coding, GitHub for version control, NetBeans for Java projects, Android Studio for mobile apps, and XAMPP for web development. With these, I can build, manage, and deploy projects efficiently."
    
    elif "what are your soft skills" in user_data or "your soft skills" in user_data or "what soft skills do you have" in user_data:
            text_to_speech.text_to_speech("Beyond technical skills, I bring a strong set of soft skills to the table. I'm an effective communicator, a team player, a natural leader, and I tackle challenges with persistence and a problem-solving mindset. Basically, I can work well with people while finding smart solutions to complex problems.")
            return "Beyond technical skills, I bring a strong set of soft skills to the table. I'm an effective communicator, a team player, a natural leader, and I tackle challenges with persistence and a problem-solving mindset. Basically, I can work well with people while finding smart solutions to complex problems."
    
    elif "what projects have you done" in user_data or "your projects" in user_data or "show me your projects" in user_data or "projects" in user_data or "portfolio" in user_data or "what have you built" in user_data or "coding projects" in user_data:
            text_to_speech.text_to_speech("I've worked on a variety of exciting projects, both academic and real-world. For example, I built a Salon Website using React for the frontend, Node.js for the backend, and MongoDB with Mongoose—a full-stack real-world project. I also developed a POS System using Java and NetBeans with a SQL backend, and a Food website called EatStreet using HTML, CSS, JavaScript, PHP, and MySQL. Additionally, I created a Food App on Android using Java. Each project helped me strengthen my coding skills, problem-solving abilities, and teamwork experience.")
            return "I've worked on a variety of exciting projects, both academic and real-world. For example, I built a Salon Website using React for the frontend, Node.js for the backend, and MongoDB with Mongoose—a full-stack real-world project. I also developed a POS System using Java and NetBeans with a SQL backend, and a Food website called EatStreet using HTML, CSS, JavaScript, PHP, and MySQL. Additionally, I created a Food App on Android using Java. Each project helped me strengthen my coding skills, problem-solving abilities, and teamwork experience."

    elif "what are your talents" in user_data or "your talents" in user_data or "what makes you special" in user_data or "your strengths and abilities" in user_data or "natural abilities" in user_data or "main talents" in user_data:
            text_to_speech.text_to_speech("I have a strong problem-solving mindset and love tackling challenges head-on. I'm a hands-on, practical developer who enjoys building real-world applications. I think systematically to solve complex problems and I'm a persistent learner, always improving my skills. I also balance academic knowledge with practical development experience, which helps me deliver solutions that actually work.")
            return "I have a strong problem-solving mindset and love tackling challenges head-on. I'm a hands-on, practical developer who enjoys building real-world applications. I think systematically to solve complex problems and I'm a persistent learner, always improving my skills. I also balance academic knowledge with practical development experience, which helps me deliver solutions that actually work."

    

    else:
        # Default response if command is unknown
        text_to_speech.text_to_speech("Sorry, I didn't understand")
        return "Sorry, I didn't understand"

# ❌ REMOVE Action() call here
# GUI will call Action(user_val) when needed
