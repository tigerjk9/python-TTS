from gtts import gTTS, gTTSError
import os
import sys

#경로를 .py파일의 실행경로로 이동, 현재 경로로 이동 (어느 폴더에서 실행해도 hi.mp3가 이 .py파일 옆에 저장된다)
os.chdir(os.path.dirname(os.path.abspath(__file__)))

text = "안녕하세요. 파이썬 공부를 열심히 하는군요. 응원합니다."

if not text.strip():
    sys.exit("읽어 줄 글자가 없습니다. text 변수에 문장을 적어 주세요.")

tts = gTTS(text=text, lang='ko')  #text변수의 문자열을 ko(한글)로 변환하여 tts변수에 바인딩한다.
try:
    tts.save("hi.mp3.tmp")  #임시 파일에 먼저 저장한다. 변환에 실패해도 원래 있던 hi.mp3는 그대로 남는다.
    os.replace("hi.mp3.tmp", "hi.mp3")  #이 .py파일과 같은 폴더에 hi.mp3의 파일이름으로 저장한다.
except gTTSError as e:
    sys.exit("음성으로 바꾸지 못했습니다. 인터넷 연결을 확인해 주세요. "
             "구글이 잠시 요청을 막았을 수도 있으니 몇 분 뒤 다시 실행해 보세요.\n(자세한 내용: %s)" % e)
finally:
    if os.path.exists("hi.mp3.tmp"):
        os.remove("hi.mp3.tmp")

print("저장했습니다:", os.path.abspath("hi.mp3"))
