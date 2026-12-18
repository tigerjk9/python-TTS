from gtts import gTTS, gTTSError
import os
import subprocess
import sys

#경로를 .py파일의 실행경로로 이동, 현재 경로로 이동
os.chdir(os.path.dirname(os.path.abspath(__file__)))

file_path = '나의텍스트.txt'
try:
    #utf-8-sig: 메모장이 파일 맨 앞에 붙이는 표시(BOM)는 빼고 읽는다.
    with open(file_path, 'rt', encoding='utf-8-sig') as f :
        read_file = f.read()
except FileNotFoundError:
    sys.exit("%s 파일이 없습니다. 이 .py파일과 같은 폴더에 있는지 확인해 주세요." % file_path)
except UnicodeDecodeError:
    sys.exit("%s 파일을 읽지 못했습니다. 메모장에서 [다른 이름으로 저장]을 누르고 인코딩을 'UTF-8'로 골라 "
             "다시 저장한 뒤 실행해 주세요." % file_path)

if not read_file.strip():
    sys.exit("%s 파일이 비어 있습니다. 읽어 줄 문장을 적고 저장해 주세요." % file_path)

tts = gTTS(text=read_file, lang='ko')

try:
    tts.save("myText.mp3.tmp")  #임시 파일에 먼저 저장하고, 성공하면 myText.mp3로 바꿔 넣는다.
    os.replace("myText.mp3.tmp", "myText.mp3")
except gTTSError as e:
    sys.exit("음성으로 바꾸지 못했습니다. 인터넷 연결을 확인해 주세요. "
             "구글이 잠시 요청을 막았을 수도 있으니 몇 분 뒤 다시 실행해 보세요.\n(자세한 내용: %s)" % e)
finally:
    if os.path.exists("myText.mp3.tmp"):
        os.remove("myText.mp3.tmp")

print("저장했습니다:", os.path.abspath("myText.mp3"))

try:
    from playsound3 import playsound  #예전 playsound는 최신 파이썬에서 설치가 안 되어 playsound3를 쓴다.
    playsound("myText.mp3")
except Exception as e:
    print("playsound3로 재생하지 못해 컴퓨터의 기본 플레이어로 엽니다. (원인: %s)" % e)
    try:
        if sys.platform == "win32":
            os.startfile("myText.mp3")
        else:
            subprocess.run(["open" if sys.platform == "darwin" else "xdg-open", "myText.mp3"], check=True)
    except Exception:
        print("기본 플레이어도 열지 못했습니다. 위 경로의 파일을 직접 열어 들어 보세요.")
