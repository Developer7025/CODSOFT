import random
import re
negative_response = [
     "no","nope","didn't work","not yet","still not working",
     "issue not fixed","problem persists","doesn't help","stuck",
     "fail","failed","nothing changed","worse","error again",
     "still having", "same issue"
]

positive_response = [
     "continue","of course","great","sure","yes","yeah","yep",
     "yup","it worked","problem solved","issue fixed","it's working",
     "that helped","all good now","it's fine now","working again",
     "back to normal","that did the trick","everything's okay",
     "success","it's fixed","booted up","connected now","faster now",
     "screen is back","internet is working","no more error","smooth now","thank you"
]

worked = [
     "Glad I could help! Need assistance with anything else?",
     "Is there anything else you'd like help with?",
     "Want to troubleshoot something else?",
     "Happy to assist! What else can I do for you?"
]

exit_response = [
     "Glad I could help! Have a great day!",
     "If you need anything else, feel free to come back anytime.",
     "You're all set! Take care!",
     "Thanks for reaching out. Goodbye!",
]

ask_expert = [
     "It seems like this issue needs a bit more expertise. I recommend reaching out to our support team for personalized help: [Support Link]",
     "Sorry, I couldn't fix that for you. Our experts can take it from here — please contact support: [Support Link]",
     "This one looks tricky. Let a human expert take over — you can reach them here: [Support Link]",
     "I've done all I can, but some problems need expert eyes. Please connect with our support team for further assistance: [Support Link]"
     ]

power_issue = [
    "won't turn on", "wont turn on", "won't turn on",
    "not turning on", "won't start", "won't boot",
    "no power", "black screen", "not booting", "won't wake",
    "not booting","no display","display not working","not showing any display"
]

slow_performance = [
    "slow", "lag", "freezing", "freezes",
    "performance issue", "takes long", "unresponsive",
    "lags", "system is slow", "delay", "not responding"
]

internet_issue = [
    "wifi not working", "no internet", "can't connect",
    "internet issue", "network problem", "no network",
    "disconnected", "network error", "internet down", "Wi-Fi not working"
]

battery_issue = [
    "battery draining", "battery issue", "not charging",
    "charging problem", "charge not lasting", "battery dies",
    "battery not working", "plugged in not charging"
]

audio_issue = [
    "no sound", "audio not working", "can't hear",
    "speaker issue", "mic not working", "sound problem",
    "muted", "volume issue", "microphone issue"
]

issue_keywords = {
    "power_issue": power_issue,
    "slow_performance": slow_performance,
    "internet_issue": internet_issue,
    "battery_issue": battery_issue,
    "audio_issue": audio_issue
}

def end_chat() :
     print(random.choice(exit_response))
     
def cannot_help() :
     print(random.choice(ask_expert))

def worked_reply():
     print(random.choice(worked))
     return input(":")

def detect_issue(user_input):
    for issue, keywords in issue_keywords.items():
        for keyword in keywords:
            if re.search(rf"\b{re.escape(keyword)}\b", user_input):
                return issue
    return "unknown_issue"

def redetect_issue(user_input):
    for issue, keywords in issue_keywords.items():
        for keyword in keywords:
            if keyword in user_input:
                return issue
    return "unknown_issue"

def check_for_reply(reply, responses):
     pattern = r'\b(?:' + '|'.join(re.escape(word) for word in responses) + r')\b'
     if re.search(pattern, reply, re.IGNORECASE) :
          return True
     else :
          return False

def ask_if_worked():
     reply = input("Did that solve your problem?:")
     if check_for_reply(reply,negative_response) :
          return False
     return True

def power_problem() :
     print(random.choice(["It looks like you're facing a power-related issue.","Sounds like your laptop isn't turning on or booting.","This seems to be a power/startup problem."]))
     print("Try the following steps:")
     print("1. Press and hold the power button for 10 seconds.")
     print("2. Disconnect charger and battery (if removable), then reconnect.")
     print("3. Plug it into a different power outlet.")
     if ask_if_worked() :
          reply = worked_reply()
          if check_for_reply(reply,positive_response):
               chat()
          else:
               end_chat()
     else :
          print("I’m sorry that didn’t work. It looks like this issue needs deeper troubleshooting. Please contact our expert support team here : [support.website.com]")

def performance_problem() :
     print(random.choice(["Your laptop seems to be running slow or lagging.","Looks like you're experiencing performance issues.","This seems to be related to system speed or freezing."]))
     print("Try the following steps:")
     print("1. Check Task Manager for high-usage apps.")
     print("2. Disable startup programs.")
     print("3. Run Disk Cleanup.")
     print("4. Restart your device.")
     if ask_if_worked() :
          reply = worked_reply()
          if check_for_reply(reply,positive_response):
               chat()
          else:
               end_chat()
     else :
          cannot_help()

def internet_problem() :
     print(random.choice(["Sounds like you're having trouble connecting to the internet.","This looks like a network or Wi-Fi connectivity issue.","You're facing an internet-related problem."]))
     print("Try the following steps:")
     print("1. Restart Wi-Fi/router.")
     print("2. Reconnect to network.")
     print("3. Run Windows Network Troubleshooter.")
     if ask_if_worked() :
          reply = worked_reply()
          if check_for_reply(reply,positive_response):
               chat()
          else:
               end_chat()
     else :
          cannot_help()

def battery_problem() :
     print(random.choice(["It looks like you're dealing with a battery or charging problem.","Sounds like your laptop isn't holding charge properly.","This seems to be related to battery health or power supply."]))
     print("Try the following steps:")
     print("1. Lower screen brightness.")
     print("2. Close background apps.")
     print("3. Check battery health using powercfg /batteryreport.")
     if ask_if_worked() :
          reply = worked_reply()
          if check_for_reply(reply,positive_response):
               chat()
          else:
               end_chat()
     else :
          cannot_help()

def audio_problem() :
     print(random.choice(["It seems like you're facing an audio or sound issue.","You're having trouble with sound or microphone.","This appears to be related to your speakers or audio device."]))
     print("Try the following steps:")
     print("1. Check volume and mute.")
     print("2. Ensure output device is correct.")
     print("3. Restart Windows Audio service.")
     if ask_if_worked() :
          reply = worked_reply()
          if check_for_reply(reply,positive_response):
               chat()
          else:
               end_chat()
     else :
          cannot_help()

def bot(user_input):
     user_input =user_input.lower()
     for _ in range(3): 
          issue = detect_issue(user_input)
          if issue == "unknown_issue":
               issue = redetect_issue(user_input)
          if issue == "power_issue":
               power_problem()
               return
          elif issue == "slow_performance":
               performance_problem()
               return
          elif issue == "internet_issue":
               internet_problem()
               return
          elif issue == "battery_issue":
               battery_problem()
               return
          elif issue == "audio_issue":
               audio_problem()
               return
          else:
               print("Please describe your issue more clearly:")
               user_input = input("Your issue: ")

     cannot_help()

def chat():
     name = input("Hi there! I'm your Windows Support Assistant. What's your name? : ")
     user_input = input(f"Nice to meet you, {name}! What issue are you facing with your Windows laptop?")
     bot(user_input)
chat()

