from flask import Flask, render_template  # Flask 클래스 임포트 #모듈(임포트)은 대문자, from은 소문자   
# flask가 밑줄쳐져 있으면 가상환경 콘다에 "먼저" 들어가서 pip install을 해야 함. 밖에서 하면 소용없음. 프로젝트 할때는 버전도 맞춰야 함. python 3.10 등등

app = Flask(__name__) # 애플리케이션 객체 생성 

@app.route('/') # 라우팅(경로 설정)   # route는 tamplates 폴더를 지칭 '/'
def home(): # 뷰 함수 정의
   return render_template('index.html')

#def hello(): # 뷰 함수 정의
#   return '<h1>안녕 내 홈페이지에 온 걸 환영해!!</h1>'  # 간단한 HTML 반환 /h1~h6까지 폰트 크기? /flask 홈페이지 만들 때 확장자가 HTML 이다. py가 아니다. 


if __name__ == '__main__':  # 메인 모듈로 실행될 때 
   app.run(debug=True) # 디버그 모드로 애플리케이션 실행

# flask는 홈페이지를 만들어주는 아이 

# Gemini 에게 홈페이지 만들어달라고 하기 : templates/ 폴더 안에 에 들어갈 랜딩페이지 html 홈페이지를 하나 만들어줄래? 파일코드도
# tamplates 폴더 안에 있어야 한다. 

# 이미지, 영상 파일을 보통 static에 주로 넣고, html 홈페이지 문서 파일만 templates에 넣는다. 

# 만든 홈페이지에서 f12(=개발자 코드) > Elements(요소) 눌러서 편집 가능

# flask 구조, 실행은 app.py에서 한다


#1/15
# 깃허브에서 데스크탑으로 내려받는 것: 클론 (이름x) 
# 일부 수정된 내용만 받는 것은: 풀?
# 데스크탑에서 깃허브로 올리는 것: 푸쉬(이름을 만들어야함) 레파스토리지를 안만들어놨기 때문에 이름을 만들어줘야함. 