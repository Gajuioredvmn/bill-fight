// 九個對手的資料。招式代號：L R 從那一邊付錢、S 塞你口袋、G 抓你的手、H 整疊推過來、B 雙手一起、I 居合、W 阿嬤付錢、E 餵你吃
// 前綴 f 假動作 q 快 d 慢半拍；+ 表示緊接著來
export const FOES=[
{id:'ade',dm:0.6,n:'同事阿德',film:'打腫臉',place:'巷口熱炒',price:1280,owe:'沒錢吃午餐時，他把便當分你一半',why:'愛面子，皮夾空了也要付',back:'半個便當',set:'s1',w:.80,s:.60,eye:.385,bar:[52,48],mus:0,
 R:[{open:['L','R','fL','L R'],pat:['L','R','fR','fL','L R','R L','fL R'],act:['pocket','laugh','drink','point','phone'],gap:.60,guard:.10},
    {open:['L R','lace'],pat:['L R L','R L','fL R','fR L R','R L R','fL fR L','qL','qR'],act:['pocket','talk','drink','point','laugh'],gap:.42,guard:.18,sp:['lace'],ult:'L R fL R L',w:.88}]},
{id:'qi',dm:0.74,n:'學妹小琪',film:'嗶',place:'嗶一下茶飲',price:1170,owe:'前輩請過你，現在換你請新人',why:'第一次領薪水，她也想請',back:'第一杯飲料',set:'s2',w:.60,s:.44,eye:.31,bar:[50,46],mus:1,
 R:[{open:['L','R L','fR','selfie'],pat:['L','R','L R','R L','fL R','qL qR','fR'],act:['phone','sip','pose','type'],gap:.50,guard:.08,sp:['selfie']},
    {open:['L R L','notify'],pat:['L R L','R L R','qL qR','fL fL R','fR L','qR qL qR','L+R'],act:['phone','sip','pose','type'],gap:.36,guard:.12,sp:['selfie'],ultsp:'notify',w:.92}]},
{id:'yi',dm:0.66,n:'秀琴阿姨',film:'我去一下洗手間',place:'金龍茶樓',price:4650,owe:'沒工作那半年，天天去她家吃飯',why:'在她眼裡，你永遠是小孩',back:'半年的晚飯',set:'s3',w:.66,s:.50,eye:.33,bar:[50,46],mus:2,
 R:[{open:['L','S','toilet'],pat:['L','R','S','L R','R S','fL R','L S'],act:['hair','tea','gossip','fan'],gap:.50,guard:.12,sp:['toilet']},
    {open:['L R S','toilet'],pat:['L R L','S L','R L S','fL S','fR L','L+R','S S','qR L'],act:['hair','tea','gossip','laugh'],gap:.38,guard:.16,sp:['toilet'],ult:'L R L R B',pal:1,w:.92}]},
{id:'jiu',dm:0.8,n:'舅舅',film:'收好收好',place:'現撈仔海產',price:9880,owe:'第一次租房子，房租是他塞的',why:'塞出去的錢，他不准人退',back:'第一個月房租',set:'s4',w:.64,s:.50,eye:.35,bar:[50,45],mus:3,
 R:[{open:['S','L','S R','drink'],pat:['S','S L','R S','dL','S S','fL S','R L'],act:['drink','laugh','eat','sway'],gap:.48,guard:.10,sp:['drink','hug']},
    {open:['S L S','hug'],pat:['S S L','dR S','S L S','fR S L','L R S','dL S','G S'],act:['drink','laugh','eat','sway'],gap:.36,guard:.14,sp:['drink','hug'],ult:'S L S R S S',w:.90}]},
{id:'lin',dm:.52,n:'林小姐',film:'一人一半',place:'夜雨西餐廳',price:3980,owe:'秀琴阿姨介紹的，第一次吃飯',why:'她從來不欠別人',back:'不是還，是想請',set:'s5',w:.58,s:.45,eye:.35,bar:[50,45],mus:4,time:[124,116],
 R:[{open:['L R','calc'],pat:['L R','R L','L R L','G','fL R','R L R','G L'],act:['napkin','wine','watch','cold'],gap:.44,guard:.14,sp:['calc']},
    {open:['L R L R','cut'],pat:['L R L R','R L R L','B','fL B','G L R','L+R','fR L R'],act:['napkin','wine','watch','cold'],gap:.34,guard:.18,sp:['calc','cut'],ult:'fL fR B L R B',w:.92}]},
{id:'hao',dm:0.95,n:'豪哥',film:'整間我包了',place:'好客宮辦桌',price:240000,owe:'最窮那年，吃了他三十頓辦桌',why:'請了一輩子，沒人敢請他',back:'三十頓辦桌',set:'s6',w:.62,s:.47,eye:.39,bar:[50,45],mus:5,
 R:[{open:['H','L R','spin'],pat:['H','L R','R L','fL R','L H','R','G'],act:['flex','cheers','shades','laugh'],gap:.46,guard:.12,sp:['spin']},
    {open:['L H','R L R','spin'],pat:['L R H','H L','fH R','R L R','qL qR H','G H','L+R'],act:['flex','cheers','shades','crack'],gap:.34,guard:.14,sp:['spin'],ult:'L R L R H',w:.90}]},
{id:'bo',dm:.48,n:'伯父',film:'伯父不說話',place:'竹月日本料理',price:16800,owe:'林小姐的爸爸，第一次見面',why:'他要看你有沒有誠意',back:'一份誠意',set:'s7',w:1.,s:.27,eye:.41,bar:[50,46],mus:6,iai:1,
 R:[{open:['I','I','toast'],pat:['I','I','I I','I'],act:['tea','close','tie','sip2'],gap:.55,guard:.10,sp:['toast']},
    {open:['fI','I I'],pat:['fI','I I','I fI','fI I','I I I','G I'],act:['tea','close','tie'],gap:.42,guard:.14,sp:['toast'],ultsp:'dark',w:.88}]},
{id:'ma',dm:0.8,n:'阿嬤',film:'阿嬤有錢',place:'團圓廳年夜飯',price:21000,owe:'你是阿嬤帶大的',why:'在她眼裡，你還是小小孩',back:'從小到大',set:'s8',w:.78,s:.62,eye:.275,bar:[50,46,45],mus:7,gran:1,
 R:[{open:['W','S','E'],pat:['W','S','E','W S','S W','E W'],act:['knit','soup','look','smile'],gap:.56,guard:.06,sp:['hanky']},
    {open:['S S','cry'],pat:['W S','S S','E S','S W S','W E','W W'],act:['knit','soup','look','smile'],gap:.42,guard:.08,sp:['cry','hanky'],w:.90},
    {open:['hanky','mem'],pat:['S W S','W S W','E W S','S S W','W W S'],act:['look','smile','soup'],gap:.34,guard:.08,sp:['hanky','cry'],ultsp:'mem',w:.82}]},
{id:'nv',dm:.54,n:'老闆娘',film:'今天老闆請',place:'好客熱炒（打烊後）',price:1318,owe:'十年前，她請了你一盤炒飯',why:'你的錢，她就是不收',back:'一盤炒飯',set:'s9',w:.54,s:.42,eye:.375,bar:[50,46,45],mus:8,
 R:[{open:['L','D','R S'],pat:['L R','R L','S L','D','fL R','G','L D'],act:['wipe','ladle','scold','hands'],gap:.42,guard:.14,sp:['dish']},
    {open:['H','D L R'],pat:['L R L','H','D S','R H','fR L R','S S','G R','L+R'],act:['wipe','ladle','scold','hands'],gap:.34,guard:.16,sp:['dish'],w:.94},
    {open:['shutter'],pat:['L R L','R L S','H L','S R','fL R L','B','qL qR','D R'],act:['wipe','scold'],gap:.26,guard:.14,sp:['dish'],w:.88}]}];
// 學到的招（打敗誰學誰的），放在桌上，點一下就用
export const SKILLS={
 ade:{n:'我錢包呢',d:'裝忙找錢包，他鬆懈了，這一段少做好幾下',item:'empty',use:1},
 qi:{n:'嗶一下',d:'手機感應，馬上付一筆，帳單往他那邊推',item:'phone',use:2},
 yi:{n:'去洗手間',d:'人先躲起來，九秒內失手，只虧一點點',item:'tea',use:1},
 jiu:{n:'收好收好',d:'直接塞進他口袋，帳單往他那邊推',item:'env',use:2},
 lin:{n:'一人一半',d:'落後的時候，拉回一半',item:'calc',use:1},
 hao:{n:'整疊拍桌',d:'桌子一震，推他一把，這一段少做幾下',item:'stackR',use:1},
 bo:{n:'瞪',d:'看著他。他接下來的動作變慢',item:'sake',use:1},
 ma:{n:'你看不起我',d:'眼淚攻擊，他變慢，也不敢下重手',item:'hanky',use:1}};
export const FUND=300000;
