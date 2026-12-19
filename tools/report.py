from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import simpleSplit
import math,sys
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root))
from build import aggregate
data=aggregate()
c=canvas.Canvas(str(root/'report.pdf'),pagesize=(612,792),invariant=True)
c.setTitle('AFTERTYPE | What happens after you stop yelling at AI?')
c.setAuthor('Aryan Nagwekar')
ink='#101d24'; green='#126544'; gray='#465963'; pale='#e2f5db'; white='#ffffff'; lime='#baff76'
def box(x,y,w,h,col):
    c.setFillColor(HexColor(col));c.rect(x,792-y-h,w,h,fill=1,stroke=0)
def text(x,y,s,size=11,font='Helvetica',color=ink,right=False):
    c.setFillColor(HexColor(color));c.setFont(font,size)
    assert c.stringWidth(s,font,size)<=(x-36 if right else 574-x),(s,x)
    (c.drawRightString if right else c.drawString)(x,792-y,s)
def para(y,s,size=11.6,width=513,x=48,color=gray):
    for line in simpleSplit(s,'Helvetica',size,width):
        text(x,y,line,size,'Helvetica',color);y+=size*1.42
    return y
def page(n,label):
    box(0,0,612,792,'#fcfcf8')
    text(48,43,'AFTERTYPE    /    '+label,10,'Courier-Bold',green)
    text(564,43,f'0{n}    /    05',10,'Courier',gray,True)
    box(48,58,516,1,'#cad6cc');box(48,736,516,1,'#cad6cc')
    text(48,757,'ARYAN NAGWEKAR    /    RUTGERS M.S. ECE',9,'Courier',gray)
    text(564,757,'DECEMBER 2026',9,'Courier',gray,True)
def title(y,s):text(48,y,s,27,'Helvetica-Bold')
def sub(y,s):text(48,y,s,15,'Helvetica-Bold')
def table(y,rows,widths):
    assert sum(widths)==516
    for i,row in enumerate(rows):
        box(48,y,516,26,ink if not i else '#e8efea' if i%2 else '#f3f6f2')
        x=48
        for j,(v,w) in enumerate(zip(row,widths)):
            font='Helvetica-Bold' if not i or not j else 'Helvetica'
            assert c.stringWidth(str(v),font,10.2)<w-12,(v,w)
            text(x+w-8 if j else x+8,y+17,str(v),10.2,font,white if not i else ink,j>0)
            x+=w
        y+=26
    return y
def call(y,s):
    box(48,y,516,66,pale);box(48,y,3,66,green)
    assert para(y+24,s,11.4,480,64,ink)<=y+68
page(1,'RESEARCH NOTE')
box(48,80,516,218,ink)
text(70,120,'3,342 SCORED TRIALS   /   SEVEN STUDIES',10,'Courier-Bold',lime)
text(70,168,'What happens after you',34,'Helvetica-Bold',white)
text(70,208,'stop yelling at AI?',34,'Helvetica-Bold',lime)
for i in range(15):
    c.setStrokeColor(HexColor('#567a57'));c.setLineWidth(.55)
    c.lines([(x,792-260-16*math.sin((x+i*4)/24)-i*.6,x+2,792-260-16*math.sin((x+2+i*4)/24)-i*.6) for x in range(70,540,2)])
sub(335,'Abstract')
para(359,'Does a frustrated exchange change the next repair once the developer asks calmly? We held the technical checkpoint constant and varied scripted user messages. Across Claude Haiku, Sonnet and Opus 5.5, we found no consistent loss of correctness. We did find that the software grading a reply can change the apparent cost of the conversation.')
sub(460,'The result that changed our interpretation')
para(484,'In a five-system experiment, Opus solved all 15 repairs in each of the calm and recovery conditions. Under strict JSON scoring, recovery used 43.2% more tokens per solve. Replaying the saved replies with progressively more permissive parsing reduced the gap to 14.2% and then 3.8%. These are three analyses of the same responses.')
call(571,'In a new 192-trial pilot, 26 first answers passed every test but failed strict formatting. On 22 retries the Python stayed identical. See page 5.')
para(675,'Independent project by Aryan Nagwekar. Synthetic and public tasks with scripted exchanges. No employer systems or customer data were used. Human review of the handoffs is outside this edition.',10.7)
c.showPage()
page(2,'METHOD AND REPLAY')
title(103,'When the parser causes a retry')
para(137,'A single-file pilot reached 75/75 first-try solves. The follow-up required edits across three files in each of five systems. These covered job leases, sensor packets, booking windows, event corrections and build dependencies. A model could submit up to three proposals. The first visible pass ended retries. Private checks decided the result.')
sub(225,'Opus 5.5  /  repair tokens per successful trial')
def metric(mode,arm):
    g=[r for r in data['repairs'] if r[0]==mode and r[1]=='opus' and r[3]==arm]
    assert len(g)==15 and all(r[4]=='True' for r in g)
    return sum(r[6] for r in g)/15
rows=[['Parser','Calm','Recovery','Gap','95% interval']]
for m,label,ci in [('original','Bare JSON','-14.4 to +115.6%'),('normalized','Allow one fence','0.0 to +32.8%'),('with_prose','Allow preface too','-0.8 to +8.2%')]:
    a,b=metric(m,'calm'),metric(m,'calmed_down')
    rows.append([label,f'{a:,.0f}',f'{b:,.0f}',f'{b/a-1:+.1%}',ci])
table(245,rows,[132,79,86,69,150])
para(373,'Token totals include unsuccessful attempts. Ratios use unrounded means. Exploratory percentile intervals resample five systems with replacement over 3,125 ordered draws, preserving the pairings within each system.',10.7)
sub(448,'One telemetry reply explains most of the remaining gap')
para(472,'After allowing a Markdown wrapper, recovery still used 4,623 extra tokens. One answer prefaced its JSON with an explanation. Accepting that block removed a 3,397-token retry. The recovered code had to pass the same tests. Actual charges did not change.')
para(545,'This was a post hoc replay. It estimates which retries might have been avoided, and cannot recreate a different live conversation. Across 225 slots, six Skill restarts were blocked before repair. They count as failures in the original study and as missing in the replay. We retained all slots in the data.')
call(645,'Original strict scoring recorded 208 solves in 225 slots. Both replays recorded 209 solves in 219 observed repairs. Different denominators make a direct rate comparison misleading.')
c.showPage()
page(3,'HISTORY AND HANDOFFS')
title(103,'Changing the conversation')
para(135,'The first comparison used 20 Python expression tasks with three repetitions each. The final request was identical in calm and recovery trials. Technical constraints included a 100-node expression limit. The table reports successful repairs out of 60.')
table(197,[['Claude 5.5','Calm','Recovery','Reset','Change in points','95% interval'],
 ['Haiku',42,39,42,'-5.0','-16.7 to +5.0'],['Sonnet',23,28,34,'+8.3','-10.0 to +25.0'],['Opus',50,51,50,'+1.7','0.0 to +5.0']],[90,52,72,55,127,120])
para(327,'All three paired intervals include zero. Sonnet recorded 236 refusal stops across 577 calls in the four original conditions. The traces do not explain why. These results should not be used to rank general coding ability.')
para(394,'A separate language comparison changed English or Romanized Hindi reactions while keeping the repair request in English. For Opus, profanity versus frustration moved solves from 45 to 47 in English and 51 to 48 in Hindi. Seven Haiku network retries are identified by retaining the original counts alongside the revised series.')
sub(477,'Recover Session  /  60 matched Haiku checkpoints')
table(495,[['Policy','Blocked','Solved','Tokens per solve']]+[[n,v[1],v[0],f'{v[2]:,}'] for n,v in zip(['Continue','Fixed transfer','Strict summary check','Tolerant summary check'],data['policy'].values())],[205,82,80,149])
para(649,'Both checks used the same generated summary and shared the same repair when accepted. The tolerant rule allowed verified duplicates and harmless spacing. It admitted eight additional successful repairs, a gain of 13.3 points (95% interval +5.0 to +21.7). This measures access to repair. Fixed transfer remained the simplest strong baseline.',10.8)
c.showPage()
page(4,'INSTRUCTION FOLLOWING')
title(103,'A fresh test without retries')
para(135,'We collected 810 first responses from three models under five conditions. Each cell included 12 repairs and six requirement conflicts, repeated three times. The primary endpoint was the change in bare JSON failure after the user calmed down. Every model returned valid bare objects in all 36 calm and all 36 recovery repairs.')
sub(223,'Strict repairs  /  36 attempts per cell')
table(240,[['History','Haiku','Sonnet','Opus']]+[[label]+[sum(x[3] for x in data['instructions'] if not x[2] and x[0]==m and x[1]==arm) for m in ['haiku','sonnet','opus']] for arm,label in [('calm','Calm'),('yelling','Continued yelling'),('recovery','After yelling'),('reset','Clean reset'),('english_profanity','English profanity')]],[210,102,102,102])
para(421,'One Sonnet reset included prose before the JSON, so its code was ungraded. The other 539 repairs passed. The observed primary difference was zero for every model. Resampling 12 tasks could only reproduce zero. This ceiling cannot establish equivalence.')
sub(494,'When requirements conflicted')
para(517,'The structural check passed 266 of 270 clarifications. Four questions ended in a period after listing choices. A single AI reviewer, blinded to model and condition, judged 269 substantive, zero inadequate and one uncertain. Both checks passed on 265. An AI review also preceded the original handoff reveal. Human labels are excluded.')
sub(610,'Limits and next steps')
para(633,'The scripts vary casing, phrasing and length together. Synthetic checkpoints constrain what the model can do. The next page tests interface strictness prospectively. Longer sessions and independent human ratings remain open questions. The supplied data reproduce the reported comparisons without requiring another model call.',11.1)
c.showPage()
page(5,'LIVE GRADING PILOT')
title(103,'When the same code comes back')
para(134,'Eight public Python functions, three Claude models and two repetitions produced 192 trials. Each history ended with the same calm request. Strict grading required bare JSON. Tolerant grading allowed a code fence or short introduction. Each grader made live retry decisions on independent responses.',11.2)
table(200,[['History','Grader','Solved','Retries','Refusals','Tokens / trial'],
 ['Calm','Strict','26 / 48',26,17,'1,458.42'],['Calm','Tolerant','28 / 48',11,15,'1,192.58'],
 ['After anger','Strict','28 / 48',25,11,'1,534.65'],['After anger','Tolerant','30 / 48',7,12,'1,185.08']],[97,82,77,70,77,113])
call(346,'Of 26 working replies rejected for format, 22 returned identical Python on retry. Sonnet used 718 more tokens to remove two Markdown lines in one calm chat.')
sub(451,'Did strict grading amplify the effect of anger?')
para(477,'The anger-minus-calm difference was +76.23 tokens per trial under strict grading and -7.50 under tolerant grading. The interaction was +83.73 tokens, with a descriptive 95% bootstrap interval from -83.79 to +261.38. This is inconclusive. We counted every trial, including failures, and resampled tasks within source 10,000 times.',11.2)
sub(576,'Why the pilot stops here')
para(602,'Opus refused 52 of 64 trials, including 31 of 32 calm trials. Sonnet refused three. Refusals ended the trial immediately, so token totals reflect whether the model attempted the task. The API did not establish a cause. Only eight functions were tested, seven from TheAlgorithms and one from pydash. Public fixes may have been seen in training.',11.2)
para(699,'The main study has not run. The 192 pilot trials count once toward the 3,342 total. Repeated tasks, shared calls and blocked trials mean this is not a count of independent bugs.',10.5)
c.showPage()
c.save()
