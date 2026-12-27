[Variables]
Text=240,236,228
Muted=165,158,148
Good=217,119,87
Warn=240,180,70
Bad=238,85,80
StatusConnecting=
StatusOk=
StatusWarn=
StatusBad=
StatusFull=
StatusUnreachable=

[Label]
FontFace=Segoe UI
FontSize=9
FontColor=#Muted#,#Dim#
AntiAlias=1
DynamicVariables=1

[Value]
FontFace=Segoe UI Semibold
FontSize=10
FontColor=#Text#,#Dim#
StringAlign=Right
AntiAlias=1
DynamicVariables=1

[Back]
Meter=Shape
Shape=Rectangle 0.5,0.5,279,(46+58*#Rows#),10 | Fill Color 28,25,23,230 | Stroke Color 255,255,255,25
DynamicVariables=1

[Dot]
Meter=Shape
Shape=Ellipse 22,26,5 | Fill Color #Good# | StrokeWidth 0

[Title]
Meter=String
X=34
Y=13
FontFace=Segoe UI Semibold
FontSize=13
FontColor=#Text#
AntiAlias=1
Text=Claude

[Status]
Meter=String
MeterStyle=Value
X=264
Y=18
FontSize=8
FontColor=#CheckedColor#
Text=#Checked#

[Row1Name]
Meter=String
MeterStyle=Label
Group=Row1
X=16
Y=46
FontColor=#Text#,#Dim#
Text=#Name1#

[Row1Pct]
Meter=String
MeterStyle=Value
Group=Row1
X=264
Y=45
Text=#Pct1#%

[Row1Bar]
Meter=Shape
Group=Row1
X=16
Y=66
DynamicVariables=1
Shape=Rectangle 0,2,248,6,3 | Fill Color 255,255,255,28 | StrokeWidth 0
Shape2=Rectangle 0,2,(#Pct1#=0?0:Max(6,248*Min(#Pct1#,100)/100)),6,3 | Fill Color #Color1#,#Dim# | StrokeWidth 0
Shape3=Rectangle (246*Max(#Mark1#,0)/100),0,2,10 | Fill Color 255,255,255,(#Mark1#<0?0:200) | StrokeWidth 0

[Row1Note]
Meter=String
MeterStyle=Label
Group=Row1
X=16
Y=79
FontSize=8
Text=#Note1#

[Row2Name]
Meter=String
MeterStyle=Label
Group=Row2
Hidden=1
X=16
Y=(#Rows#>=2?104:0)
FontColor=#Text#,#Dim#
Text=#Name2#

[Row2Pct]
Meter=String
MeterStyle=Value
Group=Row2
Hidden=1
X=264
Y=(#Rows#>=2?103:0)
Text=#Pct2#%

[Row2Bar]
Meter=Shape
Group=Row2
Hidden=1
X=16
Y=(#Rows#>=2?124:0)
DynamicVariables=1
Shape=Rectangle 0,2,248,6,3 | Fill Color 255,255,255,28 | StrokeWidth 0
Shape2=Rectangle 0,2,(#Pct2#=0?0:Max(6,248*Min(#Pct2#,100)/100)),6,3 | Fill Color #Color2#,#Dim# | StrokeWidth 0
Shape3=Rectangle (246*Max(#Mark2#,0)/100),0,2,10 | Fill Color 255,255,255,(#Mark2#<0?0:200) | StrokeWidth 0

[Row2Note]
Meter=String
MeterStyle=Label
Group=Row2
Hidden=1
X=16
Y=(#Rows#>=2?137:0)
FontSize=8
Text=#Note2#

[Row3Name]
Meter=String
MeterStyle=Label
Group=Row3
Hidden=1
X=16
Y=(#Rows#>=3?162:0)
FontColor=#Text#,#Dim#
Text=#Name3#

[Row3Pct]
Meter=String
MeterStyle=Value
Group=Row3
Hidden=1
X=264
Y=(#Rows#>=3?161:0)
Text=#Pct3#%

[Row3Bar]
Meter=Shape
Group=Row3
Hidden=1
X=16
Y=(#Rows#>=3?182:0)
DynamicVariables=1
Shape=Rectangle 0,2,248,6,3 | Fill Color 255,255,255,28 | StrokeWidth 0
Shape2=Rectangle 0,2,(#Pct3#=0?0:Max(6,248*Min(#Pct3#,100)/100)),6,3 | Fill Color #Color3#,#Dim# | StrokeWidth 0
Shape3=Rectangle (246*Max(#Mark3#,0)/100),0,2,10 | Fill Color 255,255,255,(#Mark3#<0?0:200) | StrokeWidth 0

[Row3Note]
Meter=String
MeterStyle=Label
Group=Row3
Hidden=1
X=16
Y=(#Rows#>=3?195:0)
FontSize=8
Text=#Note3#

[Row4Name]
Meter=String
MeterStyle=Label
Group=Row4
Hidden=1
X=16
Y=(#Rows#>=4?220:0)
FontColor=#Text#,#Dim#
Text=#Name4#

[Row4Pct]
Meter=String
MeterStyle=Value
Group=Row4
Hidden=1
X=264
Y=(#Rows#>=4?219:0)
Text=#Pct4#%

[Row4Bar]
Meter=Shape
Group=Row4
Hidden=1
X=16
Y=(#Rows#>=4?240:0)
DynamicVariables=1
Shape=Rectangle 0,2,248,6,3 | Fill Color 255,255,255,28 | StrokeWidth 0
Shape2=Rectangle 0,2,(#Pct4#=0?0:Max(6,248*Min(#Pct4#,100)/100)),6,3 | Fill Color #Color4#,#Dim# | StrokeWidth 0
Shape3=Rectangle (246*Max(#Mark4#,0)/100),0,2,10 | Fill Color 255,255,255,(#Mark4#<0?0:200) | StrokeWidth 0

[Row4Note]
Meter=String
MeterStyle=Label
Group=Row4
Hidden=1
X=16
Y=(#Rows#>=4?253:0)
FontSize=8
Text=#Note4#
