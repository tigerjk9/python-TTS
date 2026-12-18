from gtts import gTTS, gTTSError
import os
import subprocess
import sys

#경로를 .py파일의 실행경로로 이동, 현재 경로로 이동
os.chdir(os.path.dirname(os.path.abspath(__file__)))

text = "안녕하세요. 파이썬 공부를 열심히 하는군요. 응원합니다."

if not text.strip():
    sys.exit("읽어 줄 글자가 없습니다. text 변수에 문장을 적어 주세요.")

tts = gTTS(text=text, lang='ko')
try:
    tts.save("hi.mp3.tmp")  #임시 파일에 먼저 저장하고, 성공하면 hi.mp3로 바꿔 넣는다.
    os.replace("hi.mp3.tmp", "hi.mp3")
except gTTSError as e:
    sys.exit("음성으로 바꾸지 못했습니다. 인터넷 연결을 확인해 주세요. "
             "구글이 잠시 요청을 막았을 수도 있으니 몇 분 뒤 다시 실행해 보세요.\n(자세한 내용: %s)" % e)
finally:
    if os.path.exists("hi.mp3.tmp"):
        os.remove("hi.mp3.tmp")

print("저장했습니다:", os.path.abspath("hi.mp3"))

try:
    from playsound3 import playsound  #예전 playsound는 최신 파이썬에서 설치가 안 되어 playsound3를 쓴다.
    playsound("hi.mp3")
except Exception as e:
    print("playsound3로 재생하지 못해 컴퓨터의 기본 플레이어로 엽니다. (원인: %s)" % e)
    try:
        if sys.platform == "win32":
            os.startfile("hi.mp3")
        else:
            subprocess.run(["open" if sys.platform == "darwin" else "xdg-open", "hi.mp3"], check=True)
    except Exception:
        print("기본 플레이어도 열지 못했습니다. 위 경로의 파일을 직접 열어 들어 보세요.")
