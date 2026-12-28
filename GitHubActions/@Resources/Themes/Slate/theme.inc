[Variables]
Text=240,236,228
Muted=165,158,148
Good=88,166,255
Warn=240,180,70
Bad=238,85,80
StatusConnecting=
StatusIdle=
StatusQueued=
StatusRunning=
StatusFailed=
StatusUnreachable=

[Label]
FontFace=Segoe UI
FontSize=8
FontColor=#Muted#,#Dim#
AntiAlias=1
DynamicVariables=1

[Strong]
FontFace=Segoe UI Semibold
FontSize=9
FontColor=#Text#,#Dim#
AntiAlias=1
DynamicVariables=1

[Back]
Meter=Shape
Shape=Rectangle 0.5,0.5,279,(46+58*#Rows#),10 | Fill Color 28,25,23,230 | Stroke Color 255,255,255,25
DynamicVariables=1

[Dot]
Meter=Shape
Shape=Ellipse 22,26,5 | Fill Color #StatusColor# | StrokeWidth 0
DynamicVariables=1

[Title]
Meter=String
X=34
Y=13
FontFace=Segoe UI Semibold
FontSize=13
FontColor=#Text#
AntiAlias=1
Text=GitHub Actions

[Summary]
Meter=String
MeterStyle=Label
X=264
Y=18
StringAlign=Right
FontColor=#SummaryColor#
Text=#Summary#

[Row1Name]
Meter=String
MeterStyle=Strong
Group=Row1
LeftMouseUpAction=["#Url1#"]
X=16
Y=46
Text=#Name1#

[Row1Time]
Meter=String
MeterStyle=Strong
Group=Row1
LeftMouseUpAction=["#Url1#"]
X=264
Y=46
StringAlign=Right
Text=#Time1#

[Row1Note]
Meter=String
MeterStyle=Label
Group=Row1
LeftMouseUpAction=["#Url1#"]
X=16
Y=65
Text=#Note1#

[Row1Left]
Meter=String
MeterStyle=Label
Group=Row1
LeftMouseUpAction=["#Url1#"]
X=264
Y=65
StringAlign=Right
Text=#Left1#

[Row1Bar]
Meter=Shape
Group=Row1
X=16
Y=82
DynamicVariables=1
Shape=Rectangle 0,2,248,6,3 | Fill Color 255,255,255,28 | StrokeWidth 0
Shape2=Rectangle 0,2,(#Pct1#=0?0:Max(6,248*#Pct1#/100)),6,3 | Fill Color #Color1#,#Dim# | StrokeWidth 0

[Row2Name]
Meter=String
MeterStyle=Strong
Group=Row2
Hidden=1
LeftMouseUpAction=["#Url2#"]
X=16
Y=(#Rows#>=2?104:0)
Text=#Name2#

[Row2Time]
Meter=String
MeterStyle=Strong
Group=Row2
Hidden=1
LeftMouseUpAction=["#Url2#"]
X=264
Y=(#Rows#>=2?104:0)
StringAlign=Right
Text=#Time2#

[Row2Note]
Meter=String
MeterStyle=Label
Group=Row2
Hidden=1
LeftMouseUpAction=["#Url2#"]
X=16
Y=(#Rows#>=2?123:0)
Text=#Note2#

[Row2Left]
Meter=String
MeterStyle=Label
Group=Row2
Hidden=1
LeftMouseUpAction=["#Url2#"]
X=264
Y=(#Rows#>=2?123:0)
StringAlign=Right
Text=#Left2#

[Row2Bar]
Meter=Shape
Group=Row2
Hidden=1
X=16
Y=(#Rows#>=2?140:0)
DynamicVariables=1
Shape=Rectangle 0,2,248,6,3 | Fill Color 255,255,255,28 | StrokeWidth 0
Shape2=Rectangle 0,2,(#Pct2#=0?0:Max(6,248*#Pct2#/100)),6,3 | Fill Color #Color2#,#Dim# | StrokeWidth 0

[Row3Name]
Meter=String
MeterStyle=Strong
Group=Row3
Hidden=1
LeftMouseUpAction=["#Url3#"]
X=16
Y=(#Rows#>=3?162:0)
Text=#Name3#

[Row3Time]
Meter=String
MeterStyle=Strong
Group=Row3
Hidden=1
LeftMouseUpAction=["#Url3#"]
X=264
Y=(#Rows#>=3?162:0)
StringAlign=Right
Text=#Time3#

[Row3Note]
Meter=String
MeterStyle=Label
Group=Row3
Hidden=1
LeftMouseUpAction=["#Url3#"]
X=16
Y=(#Rows#>=3?181:0)
Text=#Note3#

[Row3Left]
Meter=String
MeterStyle=Label
Group=Row3
Hidden=1
LeftMouseUpAction=["#Url3#"]
X=264
Y=(#Rows#>=3?181:0)
StringAlign=Right
Text=#Left3#

[Row3Bar]
Meter=Shape
Group=Row3
Hidden=1
X=16
Y=(#Rows#>=3?198:0)
DynamicVariables=1
Shape=Rectangle 0,2,248,6,3 | Fill Color 255,255,255,28 | StrokeWidth 0
Shape2=Rectangle 0,2,(#Pct3#=0?0:Max(6,248*#Pct3#/100)),6,3 | Fill Color #Color3#,#Dim# | StrokeWidth 0

[Row4Name]
Meter=String
MeterStyle=Strong
Group=Row4
Hidden=1
LeftMouseUpAction=["#Url4#"]
X=16
Y=(#Rows#>=4?220:0)
Text=#Name4#

[Row4Time]
Meter=String
MeterStyle=Strong
Group=Row4
Hidden=1
LeftMouseUpAction=["#Url4#"]
X=264
Y=(#Rows#>=4?220:0)
StringAlign=Right
Text=#Time4#

[Row4Note]
Meter=String
MeterStyle=Label
Group=Row4
Hidden=1
LeftMouseUpAction=["#Url4#"]
X=16
Y=(#Rows#>=4?239:0)
Text=#Note4#

[Row4Left]
Meter=String
MeterStyle=Label
Group=Row4
Hidden=1
LeftMouseUpAction=["#Url4#"]
X=264
Y=(#Rows#>=4?239:0)
StringAlign=Right
Text=#Left4#

[Row4Bar]
Meter=Shape
Group=Row4
Hidden=1
X=16
Y=(#Rows#>=4?256:0)
DynamicVariables=1
Shape=Rectangle 0,2,248,6,3 | Fill Color 255,255,255,28 | StrokeWidth 0
Shape2=Rectangle 0,2,(#Pct4#=0?0:Max(6,248*#Pct4#/100)),6,3 | Fill Color #Color4#,#Dim# | StrokeWidth 0

[Row5Name]
Meter=String
MeterStyle=Strong
Group=Row5
Hidden=1
LeftMouseUpAction=["#Url5#"]
X=16
Y=(#Rows#>=5?278:0)
Text=#Name5#

[Row5Time]
Meter=String
MeterStyle=Strong
Group=Row5
Hidden=1
LeftMouseUpAction=["#Url5#"]
X=264
Y=(#Rows#>=5?278:0)
StringAlign=Right
Text=#Time5#

[Row5Note]
Meter=String
MeterStyle=Label
Group=Row5
Hidden=1
LeftMouseUpAction=["#Url5#"]
X=16
Y=(#Rows#>=5?297:0)
Text=#Note5#

[Row5Left]
Meter=String
MeterStyle=Label
Group=Row5
Hidden=1
LeftMouseUpAction=["#Url5#"]
X=264
Y=(#Rows#>=5?297:0)
StringAlign=Right
Text=#Left5#

[Row5Bar]
Meter=Shape
Group=Row5
Hidden=1
X=16
Y=(#Rows#>=5?314:0)
DynamicVariables=1
Shape=Rectangle 0,2,248,6,3 | Fill Color 255,255,255,28 | StrokeWidth 0
Shape2=Rectangle 0,2,(#Pct5#=0?0:Max(6,248*#Pct5#/100)),6,3 | Fill Color #Color5#,#Dim# | StrokeWidth 0
