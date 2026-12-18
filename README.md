# 파이썬으로 텍스트를 음성으로 바꾸기 (gTTS)

파이썬 코드 몇 줄로 한국어 문장을 mp3 음성 파일로 바꾸고, 바로 들어 보는 수업 예제입니다.
구글 번역의 음성 기능을 쓰는 [gTTS](https://pypi.org/project/gTTS/)로 음성을 만들고,
[playsound3](https://pypi.org/project/playsound3/)로 재생합니다.

## 수업 순서

| 순서 | 파일 | 하는 일 | 만들어지는 파일 |
| --- | --- | --- | --- |
| 1 | `main3-1.py` | `text` 변수의 문장을 음성으로 바꿔 저장합니다. | `hi.mp3` |
| 2 | `main3-2.py` | 3-1과 같이 저장한 뒤 바로 재생합니다. | `hi.mp3` |
| 3 | `main3-3.py` | `나의텍스트.txt` 파일의 글을 읽어 음성으로 바꾸고 재생합니다. | `myText.mp3` |

세 파일 모두 실행하면 먼저 자기 폴더로 이동(`os.chdir`)하므로, 어느 폴더에서 실행하든
mp3 파일은 언제나 `.py` 파일 바로 옆에 저장됩니다. 저장이 끝나면 저장한 위치를 화면에 보여 줍니다.

## 준비물

- **Python 3.10 이상** (`python --version`으로 확인합니다)
- **인터넷 연결**: 음성은 구글 서버에서 만들어지므로 인터넷이 꼭 필요합니다.

## 설치하고 실행하기

이 폴더에서 터미널(명령 프롬프트)을 열고 차례대로 입력합니다.

### Windows

```bat
py -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
python main3-1.py
```

PowerShell에서 `activate`가 막히면 활성화하지 않고 `.venv\Scripts\python main3-1.py`처럼
가상환경의 python을 바로 불러도 됩니다.

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python main3-1.py
```

`main3-2.py`, `main3-3.py`도 같은 방법으로 실행합니다.
잘 되면 `저장했습니다: ...\hi.mp3`처럼 저장 위치가 나오고, 3-2와 3-3은 소리가 납니다.

## 왜 playsound가 아니라 playsound3인가요?

예전 수업 자료는 `playsound`를 썼지만, 지금은 그대로 쓰기 어렵습니다.

- **설치가 안 됩니다.** 최신 파이썬(3.13 등)과 pip에서 `pip install playsound`(1.3.0)를 하면
  `OSError: could not get source code` 오류를 내며 설치가 실패합니다. 3-2와 3-3은 맨 위에서
  playsound를 불러오므로 아무것도 실행되지 않았습니다.
- **Windows에서 한글 경로 문제가 있습니다.** playsound는 Windows의 오래된 MCI 기능으로 재생하는데,
  `3. 텍스트를 음성으로 변환`처럼 폴더 이름에 한글이 들어가면 `Error 263 for command: open ...` 같은
  오류로 재생이 실패한다는 보고가 많습니다. `playsound==1.2.2`로 낮춰 설치하는 방법도 있지만
  더 이상 관리되지 않는 같은 프로그램입니다.

그래서 지금도 관리되고 있는 **playsound3**를 씁니다. 사용법은 `playsound("hi.mp3")`로 똑같습니다.
playsound3로 재생하지 못하면 컴퓨터의 기본 음악 프로그램(Windows는 기본 앱, macOS는 `open`,
Linux는 `xdg-open`)으로 파일을 열어 줍니다.

## 들어 있는 mp3 파일

`hi.mp3`, `myText.mp3`는 미리 만들어 둔 **예시 파일**입니다. 예제를 실행하면 새로 만든 음성으로
**덮어씁니다.** 인터넷이 끊기는 등으로 변환에 실패하면 기존 파일은 그대로 남습니다
(임시 파일에 먼저 저장한 뒤, 성공했을 때만 바꿔 넣습니다).
처음 예시로 되돌리려면 `git checkout -- hi.mp3 myText.mp3`를 입력합니다.

## 내 글로 바꿔 보기

- **3-1, 3-2의 문장 바꾸기**: `text = "..."`의 따옴표 안을 원하는 문장으로 고칩니다.
- **3-3의 글 바꾸기**: `나의텍스트.txt`를 메모장으로 열어 고친 뒤 저장합니다.
  다른 파일을 읽으려면 `file_path = '나의텍스트.txt'`의 파일 이름을 바꿉니다.
  메모장에서 저장할 때 인코딩은 **UTF-8**로 합니다.
- **언어 바꾸기**: `lang='ko'`를 `lang='en'`(영어), `lang='ja'`(일본어)처럼 바꿉니다.
- **저장 파일 이름 바꾸기**: 편집기의 바꾸기 기능(Ctrl+H)으로 `hi.mp3`를 원하는 이름으로
  한 번에 바꿉니다. 임시 파일 이름(`hi.mp3.tmp`)도 함께 바뀝니다.

## 문제가 생겼을 때

| 화면에 보이는 메시지 | 까닭 | 해결 방법 |
| --- | --- | --- |
| `OSError: could not get source code` (`pip install playsound` 도중) | 예전 playsound는 최신 파이썬에 설치되지 않습니다. | `python -m pip install -r requirements.txt`로 playsound3를 설치합니다. |
| `ModuleNotFoundError: No module named 'gtts'` | gTTS가 설치되지 않았거나 가상환경이 켜져 있지 않습니다. | 가상환경을 켜고(`activate`) 설치 명령을 다시 입력합니다. |
| `음성으로 바꾸지 못했습니다. 인터넷 연결을 확인해 주세요. ...`<br>`(자세한 내용: Failed to connect. Probable cause: Unknown)` | 인터넷이 끊겼거나, 학교·회사 방화벽이 구글 번역(translate.google.com)을 막고 있습니다. | 인터넷 연결을 확인합니다. 다른 네트워크(휴대폰 테더링 등)에서도 해 봅니다. |
| `(자세한 내용: 429 (Too Many Requests) from TTS API. ...)` | 짧은 시간에 너무 많이 요청해서 구글이 잠시 막았습니다. | 몇 분 기다렸다가 다시 실행합니다. |
| `나의텍스트.txt 파일을 읽지 못했습니다. 메모장에서 [다른 이름으로 저장]을 누르고 ...` | 글 파일이 UTF-8이 아닌 인코딩(ANSI, CP949 등)으로 저장되어 있습니다. | 메모장에서 [다른 이름으로 저장] → 인코딩 **UTF-8** → 저장합니다. |
| `나의텍스트.txt 파일이 비어 있습니다. ...` | 글 파일에 글자가 없습니다(빈칸·줄바꿈만 있음). | 읽어 줄 문장을 적고 저장합니다. |
| `나의텍스트.txt 파일이 없습니다. ...` | `.py` 파일과 같은 폴더에 글 파일이 없거나 이름이 다릅니다. | 파일 이름과 위치를 확인합니다. |
| `읽어 줄 글자가 없습니다. text 변수에 문장을 적어 주세요.` | `text`가 비어 있습니다. | 따옴표 안에 문장을 적습니다. |
| `AssertionError: No text to send to TTS API` | 글에 `...`, `?!`처럼 문장부호만 있습니다. | 소리 내어 읽을 글자를 넣습니다. |
| `playsound3로 재생하지 못해 컴퓨터의 기본 플레이어로 엽니다. (원인: No module named 'playsound3')` | playsound3가 설치되지 않았습니다. 음성 파일은 이미 저장되었습니다. | `python -m pip install -r requirements.txt`를 입력합니다. |
| `(원인: No supported audio backends on this system!)` | 리눅스에 소리를 재생할 프로그램이 없습니다. | 아래 'Linux에서 소리가 안 날 때'를 봅니다. |
| `기본 플레이어도 열지 못했습니다. 위 경로의 파일을 직접 열어 들어 보세요.` | 기본 음악 프로그램도 열 수 없었습니다. | 화면에 나온 경로의 mp3 파일을 탐색기(Finder)에서 직접 엽니다. |

### Linux에서 소리가 안 날 때

playsound3는 리눅스에서 GStreamer의 `gst-play-1.0`이나 FFmpeg의 `ffplay` 명령으로 소리를 냅니다.
둘 중 하나를 설치하면 됩니다(Ubuntu, Debian 기준).

```bash
sudo apt install ffmpeg
# 또는
sudo apt install gstreamer1.0-tools gstreamer1.0-plugins-good
```
