"""
WORDLE ULTIMATE — Enhanced Edition
Run:  python wordle_ultimate.py
Needs: Python 3.7+  (tkinter included — no pip installs needed)

2-PLAYER RULES:
  • Player 1 types one guess, presses ENTER → board updates for P1's row
  • Then Player 2 types one guess, presses ENTER → board updates for P2's row
  • They alternate every single guess until one or both solve/exhaust rows
  • Each player has their OWN 6-row board (side by side or stacked)
  • Shared secret word — first to solve wins; if tie, fewer guesses wins

TIMER:
  • Choose 5 / 10 / 15 min in Settings
  • "Start Timer" button must be pressed to begin — typing is blocked before that
  • Countdown ticks every second, colour-coded green→amber→red
  • Timer is SHARED across both players in 2-player mode
  • If time runs out, game ends immediately for both
"""

import tkinter as tk
from tkinter import ttk
import random, json, os, datetime, hashlib, math, time

# ══════════════════════════════════════════════════════════════════════════════
#  WORD BANKS
# ══════════════════════════════════════════════════════════════════════════════

EASY_5 = [
    "about","above","abuse","actor","admit","adopt","adult","after","again","agent",
    "agree","ahead","alarm","album","alert","alive","allow","alone","along","angel",
    "anger","apple","apply","arena","arise","array","aside","asset","audio","avoid",
    "awake","award","aware","awful","baker","basic","batch","beach","beard","beast",
    "begin","being","below","bench","birth","black","blade","blame","blank","blast",
    "blaze","bleed","blend","bless","blind","block","blood","bloom","blown","blues",
    "board","boost","bound","brain","brand","brave","bread","break","breed","bride",
    "bring","broke","brown","brush","buddy","build","built","bunch","burst","buyer",
    "candy","carry","catch","cause","chain","chair","charm","chart","chase","cheap",
    "check","chess","chest","chief","child","claim","class","clean","clear","click",
    "climb","clock","close","cloud","coach","coast","could","count","court","cover",
    "craft","crane","crash","crazy","cream","crime","cross","crowd","crush","curve",
    "cycle","daily","dance","death","delay","depth","devil","dirty","doubt","draft",
    "drain","drama","drawn","dream","dress","drift","drink","drive","drove","drums",
    "eagle","early","earth","eight","empty","enemy","enjoy","enter","equal","error",
    "essay","event","every","exact","extra","faint","fairy","faith","false","fancy",
    "fatal","feast","fever","field","fight","final","first","fixed","flame","flash",
    "fleet","flesh","float","flood","floor","flour","focus","force","forth","found",
    "frame","fraud","fresh","front","fruit","funny","gauge","given","glass","globe",
    "gloom","glory","glove","grace","grade","grain","grand","grant","grape","grass",
    "grave","great","green","greet","grief","grind","groan","gross","group","grown",
    "guard","guide","guilt","habit","hands","happy","harsh","heart","heavy","hotel",
    "hours","house","human","humor","hurry","ideal","image","inner","input","irony",
    "issue","jewel","judge","juice","juicy","karma","knife","knock","known","label",
    "large","later","laugh","layer","learn","least","legal","lemon","level","light",
    "logic","loose","loyal","lucky","magic","major","maker","maple","march","match",
    "media","mercy","merit","metal","might","model","money","month","moral","motor",
    "mount","mouse","mouth","movie","music","naval","nerve","never","night","noble",
    "noise","north","noted","novel","nurse","occur","ocean","offer","often","olive",
    "order","organ","other","outer","paint","panic","paper","party","paste","pause",
    "peace","peach","pearl","phase","phone","photo","piano","pilot","pinch","pixel",
    "pizza","place","plain","plane","plant","plate","point","polar","power","press",
    "price","pride","prime","print","prior","prize","probe","proof","proud","prove",
    "pulse","punch","pupil","queen","query","quest","quick","quiet","quota","quote",
    "radar","raise","rally","ranch","range","rapid","reach","ready","realm","rebel",
    "relax","reply","rider","right","river","robot","rocky","rough","round","route",
    "royal","ruler","saint","salad","sauce","scale","scene","score","scout","sense",
    "serve","seven","shade","shake","shame","shape","share","shark","sharp","sheet",
    "shelf","shell","shift","shine","shirt","shock","shore","short","shout","sight",
    "since","skill","skull","sleep","slice","slide","slope","smart","smile","smoke",
    "solar","solid","solve","sorry","south","space","spark","speak","spell","spend",
    "spine","split","spoke","spoon","sport","spray","squad","stack","staff","stage",
    "stand","start","state","steam","steel","stick","still","stock","stone","storm",
    "story","study","sugar","suite","sunny","super","surge","swamp","swear","swift",
    "swing","sword","table","taste","teach","tears","tense","terms","thank","their",
    "theme","there","these","thick","thing","think","third","those","three","throw",
    "tiger","timer","tired","token","total","touch","tower","track","trade","trail",
    "train","treat","trend","trial","tribe","trick","tried","trust","truth","twice",
    "twist","ultra","union","unite","until","upper","urban","usage","usual","valid",
    "value","vapor","vault","vital","vivid","vocal","voice","voter","waste","watch",
    "water","weave","weird","whale","where","which","while","whole","woman","women",
    "world","worry","worse","worst","worth","would","wound","wrote","yacht","yield",
    "young","youth","zebra",
]

HARD_5 = [
    "abaci","abyss","acorn","adage","adept","adorn","aegis","agile","aglow","agony",
    "atone","augur","avian","axiom","azure","badge","banjo","bayou","begot","beige",
    "belch","berth","bevel","bight","bison","blimp","bliss","bloat","boggy","borax",
    "bough","boxer","brawn","bream","brine","brisk","brood","broth","bulge","bumpy",
    "cache","cadet","cairn","carol","caste","caulk","cavil","chafe","chasm","cinch",
    "civic","cleft","clung","cobra","comet","comic","cozen","creak","creed","crest",
    "crimp","crisp","croak","crumb","crypt","cubit","culpa","cupid","cynic","datum",
    "decoy","deify","delve","depot","derby","dirge","divan","divot","dross","drupe",
    "duchy","dusky","dwarf","easel","edict","egret","elder","elegy","elide","elite",
    "emote","epoch","equip","ergot","evict","evoke","exalt","exert","extol","exude",
    "exult","facet","fetid","fiend","finch","fjord","flail","flank","fleck","flint",
    "flora","floss","flout","fluke","flume","forge","foyer","frank","frond","fungi",
    "furor","gamut","gauze","gavel","gawky","girth","gizmo","glean","glint","gloat",
    "glyph","gnash","golem","grimy","gripe","grope","grout","gruel","guile","guise",
    "gulch","gully","haiku","halve","hasty","havoc","heist","helix","hitch","hoard",
    "holly","homer","igloo","inept","infer","ingot","inter","inure","ionic","irate",
    "jaunt","joust","juror","knave","kneel","knelt","lance","lapel","larch","lasso",
    "latch","latte","leach","ledge","leech","levee","lingo","lithe","lofty","lucid",
    "lumen","lusty","lyric","maxim","melee","metro","mimic","mirth","misty","mitre",
    "mogul","moose","mourn","mulch","murky","myrrh","nadir","naive","nymph","optic",
    "ovoid","padre","pagan","parka","patsy","payer","penal","peppy","peril","petty",
    "phage","phlox","phony","plaid","plait","plank","pleat","plumb","plume","plump",
    "poach","podgy","polyp","poppy","proxy","prude","psalm","puffy","punky","pygmy",
    "quaff","quail","qualm","quash","quell","quill","quirk","rivet","rogue","roost",
    "runic","rupee","rusty","sabre","savvy","scald","scalp","scant","scamp","scone",
    "scoop","scorn","scour","scram","scrub","seedy","seize","serum","sheen","shoal",
    "shrub","shuck","siege","sigma","sinew","skiff","skimp","skunk","slang","slunk",
    "smear","snare","snide","sniff","snore","snout","snuck","splay","spoof","spore",
    "spout","sprig","spunk","staid","stale","stark","stead","steal","steep","stern",
    "stoic","stoke","stork","strap","straw","strut","stunt","suave","sulky","sully",
    "swath","synod","taboo","taffy","taint","talon","taunt","tawny","tenet","tepid",
    "thane","throe","thyme","tipsy","tithe","topaz","totem","toxic","tract","tramp",
    "trawl","tread","tripe","troth","trout","tuber","tunic","usurp","vague","vapid",
    "vaunt","venal","venom","vetch","vigil","viper","visor","vista","vodka","voila",
    "vouch","vowel","wacky","whelp","whiff","wrath","wring","yodel","zesty","zippy",
]

VALID_4 = [
    "able","acid","aged","also","area","army","away","baby","back","ball","band","bank",
    "base","bath","bear","beat","been","bell","best","bird","blow","blue","boat","body",
    "bomb","bond","bone","book","boom","born","boss","both","bowl","burn","bush","busy",
    "call","calm","camp","card","care","cart","case","cash","cast","cave","cell","chat",
    "chip","city","clap","clay","club","coal","code","coil","coin","cold","come","cook",
    "cool","cope","copy","cord","core","cork","corn","cost","coup","crew","crop","crow",
    "curl","dare","dark","data","days","dead","deal","dear","deed","deep","deny","desk",
    "diet","dine","disk","dock","done","door","dose","dots","down","drag","drew","drop",
    "drug","drum","dual","dull","dumb","dump","dune","dusk","dust","duty","each","earn",
    "ease","east","edge","else","ends","epic","even","ever","evil","exam","face","fact",
    "fail","fall","fame","farm","fast","fate","fear","feel","feet","fell","felt","file",
    "fill","film","find","fire","firm","fish","fist","flag","flat","flew","flip","flow",
    "foam","fold","folk","fond","font","food","fool","foot","fork","form","fort","foul",
    "four","free","from","fuel","full","fund","fuse","gain","gale","game","gate","gave",
    "gaze","gear","gene","germ","gift","girl","give","glad","glow","glue","goal","gold",
    "golf","gone","good","grab","grew","grid","grim","grip","grow","gulf","gust","guys",
    "half","hall","hand","hard","harm","hate","have","head","heal","heap","heat","heel",
    "held","hell","help","here","hero","hide","high","hill","hint","hire","hold","hole",
    "home","hood","hook","hope","horn","host","huge","hung","hunt","hurt","idea","idle",
    "inch","into","iron","isle","item","jail","join","joke","jump","just","keen","keep",
    "kept","kick","kill","kind","king","kiss","knit","lack","laid","lake","lamp","land",
    "lane","last","late","lawn","lazy","lead","leaf","leak","left","lend","less","lied",
    "life","lift","like","lime","limp","line","link","lion","list","live","loan","lock",
    "loft","lone","long","look","lord","lore","lose","loss","lost","loud","love","luck",
    "lung","made","mail","main","male","mall","malt","many","mark","mask","mass","mast",
    "mate","meal","mean","meat","meet","melt","memo","menu","mere","mesh","mild","mile",
    "milk","mill","mind","mine","mint","miss","mist","mode","mold","mole","mood","moon",
    "more","most","move","much","must","myth","nail","name","neat","neck","need","nest",
    "next","nice","nine","node","none","noon","norm","nose","note","oath","obey","once",
    "only","open","oval","over","owed","owns","pace","pack","page","paid","pain","pair",
    "pale","palm","park","pass","past","path","peak","peer","peel","pent","pick","pier",
    "pile","pill","pine","pipe","plan","play","plea","plot","plow","plug","poem","poet",
    "poll","polo","pond","pool","poor","pope","port","pose","post","pour","pray","prey",
    "prod","prop","pull","pump","pure","push","puts","race","rack","rage","raid","rail",
    "rain","ramp","rank","rare","rate","read","real","reap","reel","rent","rest","rice",
    "rich","ride","rind","ring","riot","rise","risk","road","roam","roar","robe","role",
    "roll","roof","room","root","rope","rose","ruin","rule","rush","rust","safe","sage",
    "sail","sale","salt","same","sand","sane","sang","save","scan","scar","seal","seam",
    "seat","seed","seek","seem","seen","self","sell","sent","shed","ship","shoe","shop",
    "shot","show","shut","sick","side","sign","silk","sing","sink","site","size","skin",
    "skip","slam","slap","slim","slip","slot","slow","slug","snap","snow","soak","soap",
    "sock","soft","soil","sold","sole","some","song","soon","sort","soul","span","spin",
    "spot","stab","star","stay","stem","step","stew","stop","stub","such","suit","sung",
    "sunk","sure","swan","swap","swim","tail","tale","talk","tall","tank","tape","task",
    "team","tear","tell","tend","tent","test","text","than","that","them","then","they",
    "thin","this","tide","tied","tier","tile","till","time","tiny","tire","toad","told",
    "toll","tomb","tone","tool","tops","tore","torn","toss","tour","town","trap","tree",
    "trim","trio","trip","true","tube","tuck","tuna","tune","turn","tusk","twin","type",
    "ugly","undo","unit","upon","used","user","vain","vary","vast","veil","vein","very",
    "vest","vice","view","vine","visa","void","wade","wage","wait","wake","walk","wall",
    "want","ward","warm","warn","warp","wars","wary","wave","ways","weak","weed","week",
    "well","wept","west","what","when","whom","wide","wild","will","wind","wine","wing",
    "wise","wish","with","wolf","wood","wool","word","wore","work","worn","wrap","yard",
    "year","zero","zone","zoom",
]

VALID_6 = [
    "absent","action","afford","flight","mirror","nation","people","planet","player",
    "pocket","police","pretty","prince","profit","public","purple","rather","reason",
    "recent","record","reduce","reform","region","remain","remove","repair","report",
    "resort","result","return","review","reward","rhythm","rocket","rubber","ruling",
    "safely","sample","school","season","secure","series","settle","severe","signal",
    "silver","simple","single","sister","slowly","social","source","spirit","spread",
    "spring","stable","stream","street","strike","strong","stupid","submit","summer",
    "sunset","supply","surely","survey","switch","system","temple","tender","tested",
    "theory","though","timber","tissue","tongue","topics","toward","travel","treaty",
    "trying","tunnel","unless","update","useful","valley","varied","victim","vision",
    "volume","wallet","wealth","weekly","weight","winter","wisdom","wonder","wooden",
    "worker","worlds","worthy","breach","broken","button","camera","cancer","cannon",
    "castle","caught","choice","chosen","circle","clever","closed","closet","course",
    "cousin","create","crisis","custom","danger","darker","decide","defend","define",
    "dinner","direct","dragon","driver","easier","editor","either","energy","engine",
    "enters","escape","estate","except","expect","expert","extend","factor","failed",
    "fallen","family","father","figure","finger","finish","flower","flying","follow",
    "forget","formal","foster","frozen","future","gained","garden","gather","gentle",
    "global","govern","ground","growth","guitar","happen","harder","health","hidden",
    "higher","highly","honest","horses","hunter","ignore","impact","indeed","infect",
    "inform","inside","insist","insure","intend","invest","island","itself","jungle",
    "junior","killed","ladder","launch","lawyer","leader","league","legacy","listen",
    "little","living","longer","looked","loosen","losing","lowest","master","matter",
    "member","mental","method","middle","minute","missed","modern","moment","mother",
    "motion","moving","murder","muscle","myself","nature","nearly","needed","normal",
    "notice","object","office","opened","option","orange","orders","origin","output",
    "oyster","paddle","parent","passed","patent","person","phrase","places","played",
    "please","pledge","poison","policy","potato","prefer","prices","priest","prison",
    "proven","puzzle","racial","random","rarely","really","recall","refuse","rescue",
    "rising","robust","rushed","saddle","safety","sector","select","senior","silent",
    "singer","skiing","slight","smooth","soccer","spoken","sports","stroke","suffer",
    "symbol","taking","target","tenant","thirty","throne","ticket","traded","tragic",
    "turkey","typing","umpire","unique","united","urgent","vacuum","vendor","verbal",
    "waited","wanted","warden","warned","wasted","weapon","winner","within","writer",
    "yellow","zombie",
]

ALL_VALID = set(
    [w.lower() for w in EASY_5] +
    [w.lower() for w in HARD_5] +
    [w.lower() for w in VALID_4] +
    [w.lower() for w in VALID_6]
)

WORD_POOLS = {4: VALID_4, 5: EASY_5, 6: VALID_6}
HARD_POOLS = {4: VALID_4, 5: HARD_5, 6: VALID_6}

DEFINITIONS = {
    "about":"Approximately; on the subject of something",
    "above":"At a higher position or level than",
    "apple":"A round fruit, typically red or green",
    "beach":"A sandy or pebbly shore beside the sea",
    "black":"The darkest colour; absence of light",
    "brain":"The organ inside the skull; intellect",
    "brave":"Ready to face danger; showing courage",
    "bread":"A baked food made from flour and water",
    "break":"To separate into pieces; a pause or rest",
    "bring":"To carry or take somewhere",
    "build":"To construct something",
    "candy":"A sweet food made primarily with sugar",
    "carry":"To hold and transport from one place to another",
    "catch":"To capture; to receive something thrown",
    "cause":"A reason or motive; to make something happen",
    "chain":"A series of linked metal rings; a sequence",
    "chair":"A seat with a back and legs for one person",
    "chart":"A visual display of information or data",
    "chase":"To pursue rapidly; to run after someone",
    "check":"To examine or verify; a mark of confirmation",
    "child":"A young human being; a son or daughter",
    "claim":"To state as fact; to take as one's own",
    "class":"A group of students; a category",
    "clean":"Free from dirt; to remove dirt",
    "clear":"Easy to see through or understand",
    "climb":"To go upward using hands and feet",
    "clock":"A device for measuring and showing the time",
    "close":"Near in distance; to shut or seal",
    "cloud":"A visible mass of water vapour in the sky",
    "coast":"Land beside a sea or ocean",
    "count":"To enumerate numbers; a total",
    "court":"A playing area; a legal tribunal",
    "craft":"A skill or trade; to make with skill",
    "crane":"A large wading bird; a machine for lifting",
    "crash":"A violent collision; to fail suddenly",
    "crazy":"Mentally unstable; extremely enthusiastic",
    "crime":"An act that is forbidden by law",
    "cross":"A shape of two lines intersecting; to be angry",
    "crowd":"A large number of people gathered together",
    "crush":"To press hard; an intense brief infatuation",
    "cycle":"A series of events that repeat; a bicycle",
    "dance":"To move rhythmically to music",
    "death":"The end of the life of a person or organism",
    "delay":"A period of time lost; to make something late",
    "depth":"The distance from top to bottom",
    "dirty":"Not clean; covered in dirt or grime",
    "doubt":"Uncertainty; to feel uncertain",
    "draft":"A first version of writing; a current of air",
    "drama":"Exciting events; plays and theatre",
    "dream":"Images during sleep; an aspiration",
    "drink":"To swallow liquid; a beverage",
    "drive":"To operate a vehicle; motivation",
    "eagle":"A large bird of prey with keen eyesight",
    "early":"Before the usual or expected time",
    "earth":"Our planet; the soil on the ground",
    "empty":"Containing nothing; to remove all contents",
    "enemy":"A person who is hostile to another",
    "enjoy":"To take pleasure in an activity",
    "enter":"To go or come into a place",
    "equal":"The same in quantity, size, or value",
    "error":"A mistake or inaccuracy",
    "event":"Something that happens; a planned occasion",
    "exact":"Completely accurate and precise",
    "faith":"Complete trust; strong religious belief",
    "false":"Not true; incorrect; artificial",
    "feast":"A large elaborate meal",
    "field":"An open area of land; a sphere of activity",
    "fight":"A physical struggle; to struggle against",
    "final":"Last; a decisive contest or examination",
    "first":"Coming before all others in order",
    "flame":"A body of burning gas; passion or love",
    "flash":"A sudden bright light; to shine briefly",
    "float":"To rest or move on a surface without sinking",
    "flood":"An overflow of water onto normally dry land",
    "floor":"The lower surface of a room",
    "focus":"The centre of attention; to concentrate on",
    "force":"Strength or energy; to compel someone",
    "found":"Past tense of find; to establish an organization",
    "frame":"A rigid structure; to surround",
    "fresh":"Newly made; not previously known",
    "front":"The part facing forward; opposite of back",
    "fruit":"The sweet produce of a plant containing seeds",
    "funny":"Causing laughter; strange or peculiar",
    "given":"Past participle of give; specified",
    "glass":"A hard transparent material; a drinking vessel",
    "globe":"A spherical object; the Earth",
    "glory":"High renown or honour; magnificence",
    "grace":"Elegance; polite goodwill",
    "grand":"Magnificent and impressive",
    "grape":"A small sweet fruit that grows in clusters",
    "grass":"Plants with narrow green leaves",
    "grave":"A burial place; very serious and solemn",
    "great":"Much above average; wonderful",
    "green":"The colour of grass; environmentally friendly",
    "grief":"Deep sorrow caused by loss",
    "group":"A number of people or things together",
    "guard":"A person who protects; to watch over",
    "guide":"A person who shows the way; to direct",
    "guilt":"The fact of having committed an offence",
    "habit":"A regular tendency or practice",
    "happy":"Feeling or showing pleasure and contentment",
    "harsh":"Unpleasantly rough or jarring; cruel",
    "heart":"The organ that pumps blood; centre of emotion",
    "heavy":"Of great weight; serious and difficult",
    "hotel":"An establishment providing accommodation",
    "house":"A building for people to live in",
    "human":"Relating to people; a person",
    "humor":"The quality of being amusing or comic",
    "hurry":"To move or act with speed",
    "image":"A representation of something; a picture",
    "issue":"An important topic; to distribute officially",
    "jewel":"A precious stone; a treasured person",
    "judge":"To form an opinion; a legal official",
    "juice":"Liquid extracted from fruit or vegetables",
    "karma":"The sum of actions affecting future fate",
    "knife":"A cutting tool with a blade and handle",
    "knock":"To strike a surface; a sound of striking",
    "known":"Recognised and familiar; famous",
    "large":"Of considerable or above average size",
    "laugh":"To make sounds expressing amusement",
    "learn":"To gain knowledge, skill, or understanding",
    "legal":"Permitted by or relating to the law",
    "lemon":"A yellow citrus fruit with sour juice",
    "light":"The natural agent enabling sight; not heavy",
    "logic":"Reasoning; a system of valid reasoning",
    "lucky":"Having good fortune; fortunate",
    "magic":"Mysterious powers; the art of illusion",
    "major":"Important and significant; a military rank",
    "march":"To walk in a military fashion; the third month",
    "match":"A game or contest; a small stick for lighting fire",
    "metal":"A hard shiny material such as iron or gold",
    "might":"Past tense of may; great power or strength",
    "model":"A representation; a person who models clothes",
    "money":"Currency; a medium of exchange; wealth",
    "month":"One of twelve divisions of a calendar year",
    "moral":"Concerned with right and wrong behaviour",
    "mouse":"A small rodent; a computer pointing device",
    "mouth":"The opening for eating and speaking",
    "movie":"A film shown in cinemas or on screen",
    "music":"Sounds organised in time to be pleasing",
    "never":"At no time; not at any point",
    "night":"The period of darkness between sunset and sunrise",
    "noble":"Belonging to aristocracy; having fine moral qualities",
    "noise":"A loud or unpleasant sound",
    "north":"The direction toward the North Pole",
    "novel":"A book-length work of fiction; new and original",
    "ocean":"The vast body of salt water covering the Earth",
    "offer":"To present for acceptance; a proposal",
    "often":"Frequently; many times",
    "order":"A command; an arrangement; to request something",
    "other":"Different from the one mentioned",
    "outer":"Located on or toward the outside",
    "paint":"Coloured liquid applied to surfaces",
    "panic":"Sudden uncontrollable fear or anxiety",
    "paper":"Material for writing on; a newspaper",
    "party":"A social gathering; a political group",
    "pause":"A temporary stop in action or speech",
    "peace":"Freedom from war or conflict; calmness",
    "peach":"A soft sweet fruit with fuzzy skin",
    "pearl":"A lustrous gem produced inside an oyster",
    "phase":"A distinct stage in a process or cycle",
    "phone":"A telephone; to call someone",
    "photo":"A photograph; a picture taken with a camera",
    "piano":"A large keyboard musical instrument",
    "pilot":"A person who flies an aircraft",
    "pizza":"An Italian dish with a round dough base",
    "place":"A position; a location; to put in a position",
    "plain":"Not decorated; flat open land",
    "plane":"An aircraft; a flat surface",
    "plant":"A living organism that grows in soil",
    "plate":"A flat dish for food; a flat sheet of metal",
    "point":"A sharp end; a score; to direct attention to",
    "power":"The ability to do something; energy; authority",
    "press":"To push firmly; journalists collectively",
    "price":"The amount of money required to buy something",
    "pride":"Satisfaction from achievements",
    "prime":"Of best quality; a prime number",
    "print":"To produce text or images on paper",
    "proof":"Evidence that establishes the truth",
    "proud":"Feeling deep pleasure from achievements",
    "prove":"To demonstrate the truth or existence of",
    "queen":"A female monarch; a playing card",
    "quest":"A long search for something important",
    "quick":"Moving or acting with speed; fast",
    "quiet":"Making little or no noise; calm",
    "radar":"A system using radio waves to detect objects",
    "raise":"To lift upward; to bring up a child",
    "range":"The area covered; a variety",
    "rapid":"Fast; happening in a short time",
    "reach":"To stretch out to; to arrive at a destination",
    "ready":"Prepared for action; willing to act",
    "realm":"A kingdom; a field or domain of activity",
    "rebel":"A person who resists authority",
    "right":"Correct; the opposite of left; a legal entitlement",
    "river":"A large natural stream of water",
    "robot":"A machine that performs tasks automatically",
    "rocky":"Full of rocks; unsteady or difficult",
    "rough":"Having an uneven surface; not exact",
    "round":"Circular in shape; a single period in sport",
    "route":"A way taken to get from one place to another",
    "royal":"Of or relating to a king or queen",
    "ruler":"A person who rules; a measuring stick",
    "saint":"A very virtuous or holy person",
    "salad":"A cold dish of vegetables or fruit",
    "sauce":"A liquid accompaniment served with food",
    "scale":"A device for weighing; a musical sequence",
    "scene":"Where an event takes place; a view",
    "score":"The number of points in a game",
    "sense":"A faculty such as sight or hearing; meaning",
    "serve":"To work for; to provide food",
    "seven":"The number 7",
    "shake":"To move rapidly back and forth",
    "shame":"A feeling of humiliation or distress",
    "shape":"The external form of something",
    "share":"A portion given to someone; to use jointly",
    "shark":"A large predatory sea fish",
    "sharp":"Having a fine edge; perceptive",
    "shift":"To move slightly; a period of work",
    "shine":"To emit light; to excel at something",
    "shirt":"A garment worn on the upper body",
    "shock":"A sudden disturbing impact or surprise",
    "shore":"Land at the edge of the sea or a lake",
    "short":"Having little length or height; brief",
    "shout":"To say something very loudly",
    "sight":"The faculty of seeing; a thing worth seeing",
    "since":"From a past time until now",
    "skill":"The ability to do something well; expertise",
    "skull":"The bony structure that forms the head",
    "sleep":"A natural periodic state of rest",
    "smart":"Having quick intelligence; to feel sharp pain",
    "smile":"A pleased facial expression",
    "smoke":"Gas and particles from burning",
    "solar":"Relating to or determined by the sun",
    "solid":"Firm and stable; not hollow; reliable",
    "solve":"To find the answer or solution to a problem",
    "sorry":"Feeling regret, sympathy, or penitence",
    "south":"The direction toward the South Pole",
    "space":"A continuous area or expanse; outer space",
    "spark":"A small fiery particle; to stimulate interest",
    "speak":"To say words; to communicate verbally",
    "spell":"A period of time; to write the letters of a word",
    "spend":"To pay out money; to pass time",
    "split":"To divide into parts",
    "sport":"A competitive physical activity or game",
    "stack":"A pile of things; to arrange in a pile",
    "staff":"A group of employees; a stick or rod",
    "stage":"A raised platform; a period in a process",
    "stand":"To be in an upright position; to tolerate",
    "start":"To begin an activity; the beginning",
    "state":"A condition; a nation; to say formally",
    "steam":"Water vapour; to cook food using steam",
    "steel":"A strong metal alloy of iron and carbon",
    "stick":"A thin piece of wood; to adhere to a surface",
    "still":"Not moving; even now; nevertheless",
    "stock":"A supply of goods; farm animals; shares",
    "stone":"A small piece of rock; a unit of weight",
    "storm":"Violent weather conditions; to attack furiously",
    "story":"A narrative account; a floor of a building",
    "study":"The devotion of time to learning",
    "sugar":"A sweet crystalline substance used in food",
    "sunny":"Bright with sunlight; cheerful",
    "super":"Very good; above; a superintendent",
    "surge":"A sudden powerful rush; to move in a wave",
    "swear":"To make a solemn promise; to use bad language",
    "swift":"Moving quickly; a fast-flying bird",
    "swing":"To move back and forth; a seat on ropes",
    "sword":"A weapon with a long metal blade",
    "table":"A piece of furniture with a flat top",
    "taste":"The sense of flavour; to sample food",
    "teach":"To give knowledge or instruction",
    "tears":"Drops of liquid from the eyes when crying",
    "tense":"Not relaxed; a grammatical verb form",
    "terms":"Conditions of an agreement; words or expressions",
    "thank":"To express gratitude to someone",
    "their":"Belonging to or associated with them",
    "theme":"A subject or topic; a recurring musical phrase",
    "thing":"An object; a matter or circumstance",
    "think":"To use the mind; to have a belief",
    "third":"Coming after second; one of three equal parts",
    "three":"The number 3",
    "throw":"To propel something through the air",
    "tiger":"A large striped wild cat from Asia",
    "tired":"Feeling a need to sleep; bored or fed up",
    "total":"The whole amount; complete and absolute",
    "touch":"To make contact with; a small amount",
    "tower":"A tall narrow building or structure",
    "track":"A path or course; to follow or monitor",
    "trade":"Commercial activity; an exchange of goods",
    "trail":"A path through countryside; to drag behind",
    "train":"A railway vehicle; to teach and practise skills",
    "treat":"To deal with; a special pleasant thing",
    "trend":"A general direction; a current fashion",
    "trial":"A formal legal examination; a test",
    "tribe":"A social group linked by common ancestry",
    "trick":"A cunning or skilful act; to deceive",
    "trust":"Belief in reliability or truth; to rely on",
    "truth":"That which is true or factual",
    "twice":"Two times; on two occasions",
    "twist":"To turn or rotate; an unexpected development",
    "union":"A group joined together; a workers organisation",
    "unite":"To come together as a whole",
    "until":"Up to the point in time when",
    "upper":"Higher in position, rank, or status",
    "urban":"Relating to a city or town",
    "usual":"Habitual; done or occurring regularly",
    "valid":"Legally binding; logically sound",
    "value":"Worth; importance; to regard highly",
    "vault":"An arched roof; a secure room; to leap over",
    "vital":"Absolutely necessary; full of life",
    "vivid":"Bright; producing clear mental images",
    "voice":"Sound made in speaking; an opinion expressed",
    "waste":"Useless material; to use carelessly",
    "watch":"To observe carefully; a wrist timepiece",
    "water":"The liquid essential for all life",
    "weird":"Strange or unusual; supernatural",
    "whale":"A very large sea mammal",
    "while":"During the time that; a period of time",
    "whole":"Complete; not divided; entire",
    "woman":"An adult female human being",
    "women":"Plural of woman",
    "world":"The earth and all life on it",
    "worry":"To feel anxious; to cause anxiety",
    "worse":"More bad; less good than before",
    "worst":"Most bad; least good of all",
    "worth":"Value; deserving of",
    "would":"Past tense of will; expressing a condition",
    "wound":"An injury to the body; past tense of wind",
    "wrote":"Past tense of write",
    "yacht":"A sailing or motor vessel used for pleasure",
    "yield":"To produce or provide; to give way",
    "young":"Not yet old; in an early stage of life",
    "youth":"The period of being young; young people",
    "zebra":"An African animal with black and white stripes",
}

# ══════════════════════════════════════════════════════════════════════════════
#  CONSTANTS
# ══════════════════════════════════════════════════════════════════════════════

ROWS     = 6
CELL_PAD = 5

DARK = {
    "bg":"#121213","bg2":"#1a1a1b","fg":"#ffffff","fg2":"#818384",
    "border":"#3a3a3c","correct":"#538d4e","present":"#b59f3b",
    "absent":"#3a3a3c","key_bg":"#818384","sep":"#3a3a3c",
    "toast_bg":"#ffffff","toast_fg":"#000000","btn":"#538d4e",
    "hc_c":"#f5793a","hc_p":"#85c0f9",
    "warn":"#e74c3c",
    "p1_bg":"#1a2744","p1_fg":"#5b9bd5","p1_hl":"#2e5fa3",
    "p2_bg":"#2a1a0a","p2_fg":"#e0854a","p2_hl":"#c0622a",
    "timer_ok":"#538d4e","timer_warn":"#b59f3b","timer_danger":"#e74c3c",
}
LIGHT = {
    "bg":"#ffffff","bg2":"#f0f0f0","fg":"#000000","fg2":"#787c7e",
    "border":"#d3d6da","correct":"#6aaa64","present":"#c9b458",
    "absent":"#787c7e","key_bg":"#d3d6da","sep":"#d3d6da",
    "toast_bg":"#333333","toast_fg":"#ffffff","btn":"#6aaa64",
    "hc_c":"#f5793a","hc_p":"#85c0f9",
    "warn":"#e74c3c",
    "p1_bg":"#dce8f5","p1_fg":"#1a5fa0","p1_hl":"#a8cce8",
    "p2_bg":"#fdebd0","p2_fg":"#b04800","p2_hl":"#f5c799",
    "timer_ok":"#6aaa64","timer_warn":"#c9b458","timer_danger":"#e74c3c",
}
THEMES = {"dark": DARK, "light": LIGHT}

DATA_FILE = os.path.join(os.path.expanduser("~"), ".wordle_ultimate_save.json")

# ══════════════════════════════════════════════════════════════════════════════
#  DATA MANAGER
# ══════════════════════════════════════════════════════════════════════════════

class DataManager:
    def __init__(self):
        self.data = self._load()

    def _defaults(self):
        return {
            "settings": {
                "theme":"dark","high_contrast":False,
                "word_length":5,"difficulty":"easy",
                "hard_mode":False,"game_mode":"random",
                "player_mode":"solo","timer_minutes":0,
                "p1_name":"Player 1","p2_name":"Player 2",
            },
            "stats": {
                "played":0,"won":0,"streak":0,"max_streak":0,
                "distribution":{"1":0,"2":0,"3":0,"4":0,"5":0,"6":0},
                "daily_date":"","daily_done":False,
                "total_time_seconds":0,"best_time_seconds":0,
                "total_accuracy":0.0,
            },
            "leaderboard": [],
        }

    def _load(self):
        if os.path.exists(DATA_FILE):
            try:
                with open(DATA_FILE) as f:
                    saved = json.load(f)
                d = self._defaults()
                for k in d:
                    if k not in saved:
                        saved[k] = d[k]
                    elif isinstance(d[k], dict):
                        for kk in d[k]:
                            if kk not in saved[k]:
                                saved[k][kk] = d[k][kk]
                return saved
            except Exception:
                pass
        return self._defaults()

    def save(self):
        try:
            with open(DATA_FILE, "w") as f:
                json.dump(self.data, f, indent=2)
        except Exception:
            pass

    def get(self, *keys):
        d = self.data
        for k in keys:
            d = d[k]
        return d

    def set(self, value, *keys):
        d = self.data
        for k in keys[:-1]:
            d = d[k]
        d[keys[-1]] = value
        self.save()

    def record_win(self, attempts, elapsed_seconds=0, accuracy=0.0):
        s = self.data["stats"]
        s["played"] += 1
        s["won"]    += 1
        s["streak"] += 1
        if s["streak"] > s["max_streak"]:
            s["max_streak"] = s["streak"]
        key = str(min(attempts, 6))
        s["distribution"][key] = s["distribution"].get(key, 0) + 1
        s["total_time_seconds"] += int(elapsed_seconds)
        if elapsed_seconds > 0:
            if s["best_time_seconds"] == 0 or elapsed_seconds < s["best_time_seconds"]:
                s["best_time_seconds"] = int(elapsed_seconds)
        played = s["played"]
        s["total_accuracy"] = ((s["total_accuracy"] * (played - 1)) + accuracy) / played
        self.save()

    def record_loss(self):
        s = self.data["stats"]
        s["played"] += 1
        s["streak"]  = 0
        self.save()

    def add_leaderboard(self, name, attempts, word, wlen, diff,
                        elapsed_seconds=0, accuracy=0.0, player_label="Solo"):
        mins, secs = divmod(int(elapsed_seconds), 60)
        time_str = f"{mins:02d}:{secs:02d}" if elapsed_seconds > 0 else "--:--"
        self.data["leaderboard"].append({
            "name": name[:16], "attempts": attempts, "word": word.upper(),
            "wlen": wlen, "diff": diff, "date": datetime.date.today().isoformat(),
            "time": time_str, "accuracy": round(accuracy, 1), "player": player_label,
        })
        def sort_key(x):
            t = x.get("time","--:--")
            try:
                p = t.split(":"); ts = int(p[0])*60+int(p[1])
            except Exception:
                ts = 99999
            return (x["attempts"], ts)
        self.data["leaderboard"].sort(key=sort_key)
        self.data["leaderboard"] = self.data["leaderboard"][:50]
        self.save()


# ══════════════════════════════════════════════════════════════════════════════
#  MAIN APPLICATION
# ══════════════════════════════════════════════════════════════════════════════

class WordleApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.dm = DataManager()
        self.title("Wordle Ultimate")
        self.minsize(520, 720)
        self.resizable(True, True)

        s = self.dm.get("settings")
        self.theme_name    = s["theme"]
        self.T             = THEMES[self.theme_name]
        self.high_contrast = s["high_contrast"]
        self.word_length   = s["word_length"]
        self.difficulty    = s["difficulty"]
        self.hard_mode     = s["hard_mode"]
        self.game_mode     = s["game_mode"]
        self.player_mode   = s.get("player_mode","solo")
        self.timer_minutes = s.get("timer_minutes", 0)
        self.p1_name       = s.get("p1_name","Player 1")
        self.p2_name       = s.get("p2_name","Player 2")

        # ── Timer state ──
        self._timer_running   = False
        self._timer_remaining = 0
        self._timer_job       = None
        self._game_start_time = None   # wall-clock time when game actually started

        # ── Init game state ──
        self._init_game_state()
        self._build_ui()
        self._apply_theme()
        self.bind_all("<Key>", self._on_key)
        self.after(300, self._check_daily)

    # ═══════════════════════════════════════════════════════════════════
    #  GAME STATE
    # ═══════════════════════════════════════════════════════════════════

    def _init_game_state(self):
        """Full reset of all game state."""
        self.secret = ""
        self._pick_word()

        # Per-player independent state
        # Each entry: rows of (guess_str, result_list) already submitted
        self.p_grid   = [[], []]     # p_grid[0] = P1 rows, p_grid[1] = P2 rows
        self.p_done   = [False, False]  # True when that player has solved/exhausted
        self.p_won    = [False, False]
        self.p_rows   = [0, 0]       # next row index per player
        self.p_key_states = [{}, {}]
        self.p_hard_hints = [[], []]
        self.p_hint_count = [1, 1]
        self.p_elapsed    = [0.0, 0.0]  # seconds taken when finished

        # Current typing buffer (belongs to the active player)
        self.cur_guess = []
        self.cur_col   = 0

        # Which player's turn it is (0 or 1)
        self.active    = 0  # index: 0=P1, 1=P2

        self.game_over        = False
        self.answer_revealed  = False

        # Timer
        self._stop_timer()
        self._game_start_time = None
        if self.timer_minutes == 0:
            self._game_start_time = time.time()

    def _pick_word(self):
        pool = (HARD_POOLS if self.difficulty == "hard" else WORD_POOLS).get(self.word_length, EASY_5)
        if self.game_mode == "daily":
            seed = int(hashlib.md5(
                (datetime.date.today().isoformat() + str(self.word_length)).encode()
            ).hexdigest(), 16) % (10**9)
            self.secret = random.Random(seed).choice(pool).upper()
        else:
            self.secret = random.choice(pool).upper()

    def _check_daily(self):
        today = datetime.date.today().isoformat()
        if (self.game_mode == "daily" and
                self.dm.get("stats","daily_date") == today and
                self.dm.get("stats","daily_done")):
            self._show_toast("Daily already played! Come back tomorrow 📅", 4000)

    def _elapsed(self):
        if self._game_start_time is None:
            return 0.0
        return time.time() - self._game_start_time

    def _accuracy_for(self, idx):
        grid = self.p_grid[idx]
        if not grid:
            return 0.0
        total = len(grid) * self.word_length
        correct = sum(1 for _,res in grid for r in res if r=="correct")
        return round(100.0 * correct / total, 1) if total else 0.0

    # ═══════════════════════════════════════════════════════════════════
    #  UI BUILD
    # ═══════════════════════════════════════════════════════════════════

    def _build_ui(self):
        # ── Header ──
        self.frm_header = tk.Frame(self, height=52)
        self.frm_header.pack(fill="x")
        self.frm_header.pack_propagate(False)

        self.btn_help = tk.Button(self.frm_header, text="?",
            font=("Courier",14,"bold"), width=3, relief="flat", bd=0, cursor="hand2",
            command=self._show_help)
        self.btn_help.pack(side="left", padx=10, pady=8)

        self.lbl_title = tk.Label(self.frm_header, text="WORDLE ULTIMATE",
            font=("Courier",17,"bold"))
        self.lbl_title.pack(side="left", expand=True)

        for txt, cmd in [("🏆", self._show_leaderboard),
                          ("📊", self._show_stats),
                          ("⚙",  self._show_settings)]:
            tk.Button(self.frm_header, text=txt, font=("Courier",13), width=3,
                      relief="flat", bd=0, cursor="hand2", command=cmd
                      ).pack(side="right", padx=2, pady=8)
        self.header_btns = self.frm_header.winfo_children()[1:]

        # ── Sep ──
        self.frm_sep = tk.Frame(self, height=1)
        self.frm_sep.pack(fill="x")

        # ── Mode label ──
        self.var_mode = tk.StringVar()
        self.lbl_mode = tk.Label(self, textvariable=self.var_mode, font=("Courier",9))
        self.lbl_mode.pack(pady=(3,0))
        self._update_mode_label()

        # ── Timer bar ──
        self.frm_timer_bar = tk.Frame(self, height=34)
        self.frm_timer_bar.pack(fill="x", padx=10)
        self.frm_timer_bar.pack_propagate(False)

        self.var_timer = tk.StringVar(value="")
        self.lbl_timer = tk.Label(self.frm_timer_bar, textvariable=self.var_timer,
            font=("Courier",14,"bold"))
        self.btn_start_timer = tk.Button(self.frm_timer_bar,
            font=("Courier",10,"bold"), relief="flat", bd=0, cursor="hand2",
            command=self._start_timer)
        self._refresh_timer_bar()

        # ── Turn banner (2-player) ──
        self.frm_turn = tk.Frame(self, height=30)
        self.frm_turn.pack(fill="x")
        self.frm_turn.pack_propagate(False)
        self.var_turn = tk.StringVar(value="")
        self.lbl_turn = tk.Label(self.frm_turn, textvariable=self.var_turn,
            font=("Courier",11,"bold"))
        self._refresh_turn_banner()

        # ── Toast ──
        self.var_toast = tk.StringVar(value="")
        self.frm_toast = tk.Frame(self, height=28)
        self.frm_toast.pack(fill="x")
        self.frm_toast.pack_propagate(False)
        self.lbl_toast = tk.Label(self.frm_toast, textvariable=self.var_toast,
            font=("Courier",10,"bold"), padx=12, pady=1)

        # ── Grid area ──
        self.frm_grids = tk.Frame(self)
        self.frm_grids.pack(fill="both", expand=True, padx=6, pady=4)

        # Solo: single canvas; 2-player: two side-by-side canvases
        self.canvas_p  = []  # one or two Canvas widgets
        self.cells_p   = []  # list of dicts (r,c)->item ids
        self.letters_p = []
        self._build_grid_canvases()

        # ── On-screen keyboard ──
        self.frm_kb = tk.Frame(self)
        self.frm_kb.pack(fill="x", padx=4, pady=(0,4))
        self.key_btns = {}
        self._build_keyboard()

        # ── Bottom toolbar ──
        self.frm_bot = tk.Frame(self)
        self.frm_bot.pack(fill="x", pady=(0,6))

        self.btn_hint = tk.Button(self.frm_bot, text="💡 Hint (1 left)",
            font=("Courier",9,"bold"), relief="flat", bd=0, cursor="hand2",
            command=self._use_hint)
        self.btn_hint.pack(side="left", padx=8, ipadx=6, ipady=4)

        self.btn_reveal = tk.Button(self.frm_bot, text="👁 Reveal Answer",
            font=("Courier",9,"bold"), relief="flat", bd=0, cursor="hand2",
            command=self._reveal_answer)
        self.btn_reveal.pack(side="left", padx=4, ipadx=6, ipady=4)

        self.btn_share = tk.Button(self.frm_bot, text="📋 Share",
            font=("Courier",9,"bold"), relief="flat", bd=0, cursor="hand2",
            command=self._share)
        self.btn_share.pack(side="left", padx=4, ipadx=6, ipady=4)

        self.btn_new = tk.Button(self.frm_bot, text="🔄  New Game",
            font=("Courier",9,"bold"), relief="flat", bd=0, cursor="hand2",
            command=self._new_game)
        self.btn_new.pack(side="right", padx=10, ipadx=10, ipady=4)

    def _build_grid_canvases(self):
        for w in self.frm_grids.winfo_children():
            w.destroy()
        self.canvas_p  = []
        self.cells_p   = []
        self.letters_p = []

        if self.player_mode == "2player":
            # Two side-by-side panels
            for idx in range(2):
                name   = self.p1_name if idx == 0 else self.p2_name
                color  = self.T["p1_fg"] if idx == 0 else self.T["p2_fg"]
                bg_col = self.T["p1_bg"] if idx == 0 else self.T["p2_bg"]

                pnl = tk.Frame(self.frm_grids, bg=bg_col, bd=2, relief="flat")
                pnl.pack(side="left", fill="both", expand=True, padx=3)

                tk.Label(pnl, text=name, font=("Courier",10,"bold"),
                         bg=bg_col, fg=color).pack(pady=(4,1))

                cv = tk.Canvas(pnl, highlightthickness=0, bg=bg_col)
                cv.pack(fill="both", expand=True, padx=4, pady=4)
                cv.bind("<Configure>", lambda e, i=idx: self._redraw_grid(i))

                self.canvas_p.append(cv)
                self.cells_p.append({})
                self.letters_p.append({})
        else:
            cv = tk.Canvas(self.frm_grids, highlightthickness=0, bg=self.T["bg"])
            cv.pack(fill="both", expand=True)
            cv.bind("<Configure>", lambda e: self._redraw_grid(0))
            self.canvas_p.append(cv)
            self.cells_p.append({})
            self.letters_p.append({})

    def _build_keyboard(self):
        for w in self.frm_kb.winfo_children():
            w.destroy()
        self.key_btns = {}
        rows = [
            list("QWERTYUIOP"),
            list("ASDFGHJKL"),
            ["ENTER"] + list("ZXCVBNM") + ["⌫"],
        ]
        for row_keys in rows:
            rf = tk.Frame(self.frm_kb)
            rf.pack(pady=2)
            for ltr in row_keys:
                wide = ltr in ("ENTER","⌫")
                btn = tk.Button(rf, text=ltr, font=("Courier",10,"bold"),
                    width=3 if wide else 2, relief="flat", bd=0, cursor="hand2",
                    command=lambda l=ltr: self._key_press(l))
                btn.pack(side="left", padx=1, ipadx=3 if wide else 1, ipady=8)
                self.key_btns[ltr] = btn

    # ═══════════════════════════════════════════════════════════════════
    #  TIMER
    # ═══════════════════════════════════════════════════════════════════

    def _refresh_timer_bar(self):
        for w in self.frm_timer_bar.winfo_children():
            w.pack_forget()
        if self.timer_minutes == 0:
            return
        if not self._timer_running and self._game_start_time is None:
            # Waiting for press
            self.btn_start_timer.config(
                text=f"▶  Start  {self.timer_minutes}-min Timer")
            self.btn_start_timer.pack(expand=True, pady=4, ipadx=14, ipady=4)
        else:
            self.lbl_timer.pack(expand=True, pady=2)

    def _start_timer(self):
        if self._timer_running or self._game_start_time is not None:
            return
        self._timer_remaining = self.timer_minutes * 60
        self._timer_running   = True
        self._game_start_time = time.time()
        self._refresh_timer_bar()
        self._refresh_turn_banner()
        self._tick_timer()

    def _tick_timer(self):
        if not self._timer_running:
            return
        if self._timer_remaining <= 0:
            self._timer_running = False
            self.var_timer.set("⏰  TIME'S UP!")
            self.lbl_timer.config(fg=self.T["timer_danger"])
            if not self.game_over:
                self.game_over = True
                self.dm.record_loss()
                self._show_toast("⏰ Time's up! Game over!", 3000)
                self.after(3200, lambda: self._end_dialog())
            return
        mins, secs = divmod(self._timer_remaining, 60)
        self.var_timer.set(f"⏱  {mins:02d}:{secs:02d}")
        if self._timer_remaining > 60:
            self.lbl_timer.config(fg=self.T["timer_ok"])
        elif self._timer_remaining > 20:
            self.lbl_timer.config(fg=self.T["timer_warn"])
        else:
            self.lbl_timer.config(fg=self.T["timer_danger"])
        self._timer_remaining -= 1
        self._timer_job = self.after(1000, self._tick_timer)

    def _stop_timer(self):
        self._timer_running = False
        if self._timer_job:
            try:
                self.after_cancel(self._timer_job)
            except Exception:
                pass
            self._timer_job = None

    # ═══════════════════════════════════════════════════════════════════
    #  TURN BANNER
    # ═══════════════════════════════════════════════════════════════════

    def _refresh_turn_banner(self):
        for w in self.frm_turn.winfo_children():
            w.pack_forget()
        if self.player_mode != "2player" or self.game_over:
            return
        # Block if waiting for timer
        if self.timer_minutes > 0 and not self._timer_running and self._game_start_time is None:
            return
        idx   = self.active
        name  = self.p1_name if idx == 0 else self.p2_name
        fg    = self.T["p1_fg"] if idx == 0 else self.T["p2_fg"]
        bg    = self.T["p1_bg"] if idx == 0 else self.T["p2_bg"]
        row   = self.p_rows[idx]
        self.var_turn.set(f"🎮  {name}'s Turn  —  Guess {row+1} of {ROWS}")
        self.lbl_turn.config(fg=fg, bg=bg)
        self.lbl_turn.pack(expand=True, fill="x", padx=0)
        self.frm_turn.config(bg=bg)

    # ═══════════════════════════════════════════════════════════════════
    #  GRID DRAWING
    # ═══════════════════════════════════════════════════════════════════

    def _cell_size(self, idx=0):
        cv = self.canvas_p[idx]
        w  = max(cv.winfo_width(),  80)
        h  = max(cv.winfo_height(), 80)
        sw = (w - (self.word_length + 1) * CELL_PAD) // self.word_length
        sh = (h - (ROWS + 1) * CELL_PAD) // ROWS
        return max(22, min(sw, sh, 68))

    def _redraw_grid(self, idx=0):
        cv = self.canvas_p[idx]
        cv.delete("all")
        self.cells_p[idx]   = {}
        self.letters_p[idx] = {}
        cs  = self._cell_size(idx)
        gw  = self.word_length * cs + (self.word_length - 1) * CELL_PAD
        gh  = ROWS * cs + (ROWS - 1) * CELL_PAD
        cw  = cv.winfo_width()
        ch  = cv.winfo_height()
        ox  = max(0, (cw - gw) // 2)
        oy  = max(0, (ch - gh) // 2)
        fsz = max(10, cs // 2)
        bg_fill = cv.cget("bg")

        for r in range(ROWS):
            for c in range(self.word_length):
                x1 = ox + c * (cs + CELL_PAD)
                y1 = oy + r * (cs + CELL_PAD)
                x2 = x1 + cs
                y2 = y1 + cs
                rect = cv.create_rectangle(x1,y1,x2,y2,
    outline=self.T["border"], width=2, fill="#ffffff")
                txt = cv.create_text((x1+x2)//2,(y1+y2)//2,
    text="", font=("Courier",fsz,"bold"), fill="#000000")
                self.cells_p[idx][(r,c)]   = (rect,x1,y1,x2,y2)
                self.letters_p[idx][(r,c)] = txt

        self._restore_grid(idx)

    def _restore_grid(self, idx):
        cv  = self.canvas_p[idx]
        cs  = self._cell_size(idx)
        fsz = max(10, cs // 2)
        cm  = self._color_map()

        # Paint committed rows
        for r, (guess, result) in enumerate(self.p_grid[idx]):
            for c in range(self.word_length):
                color = cm[result[c]]
                rect,x1,y1,x2,y2 = self.cells_p[idx][(r,c)]
                cv.itemconfig(rect, fill=color, outline=color)
                cv.itemconfig(self.letters_p[idx][(r,c)],
                    text=guess[c], fill="#ffffff", font=("Courier",fsz,"bold"))

        # If this is the active player's board, show typing buffer
        if idx == self.active and not self.game_over and not self.answer_revealed:
            row = self.p_rows[idx]
            for c, ltr in enumerate(self.cur_guess):
                if (row,c) in self.cells_p[idx]:
                    rect,*_ = self.cells_p[idx][(row,c)]
                    cv.itemconfig(rect, outline="#999999")
                    cv.itemconfig(self.letters_p[idx][(row,c)],
                        text=ltr, fill=self.T["fg"], font=("Courier",fsz,"bold"))

    def _redraw_all(self):
        for i in range(len(self.canvas_p)):
            self._redraw_grid(i)

    # Paint only the active typing state onto the active board
    def _paint_typing(self):
        idx = self.active
        if idx >= len(self.canvas_p):
            return
        cv  = self.canvas_p[idx]
        cs  = self._cell_size(idx)
        fsz = max(10, cs // 2)
        row = self.p_rows[idx]

        # Clear the current row first
        for c in range(self.word_length):
            if (row,c) in self.cells_p[idx]:
                rect,*_ = self.cells_p[idx][(row,c)]
                cv.itemconfig(rect, fill=self.T["bg"], outline=self.T["border"])
                cv.itemconfig(self.letters_p[idx][(row,c)], text="")

        # Paint what's been typed
        for c, ltr in enumerate(self.cur_guess):
            if (row,c) in self.cells_p[idx]:
                rect,*_ = self.cells_p[idx][(row,c)]
                cv.itemconfig(rect, outline="#999999")
                cv.itemconfig(self.letters_p[idx][(row,c)],
                    text=ltr, fill=self.T["fg"], font=("Courier",fsz,"bold"))

    # ═══════════════════════════════════════════════════════════════════
    #  KEYBOARD INPUT
    # ═══════════════════════════════════════════════════════════════════

    def _on_key(self, event):
        if isinstance(self.focus_get(), tk.Entry):
            return
        k = event.keysym
        if k in ("Return","KP_Enter"):
            self._key_press("ENTER")
        elif k in ("BackSpace","Delete"):
            self._key_press("⌫")
        elif len(k) == 1 and k.isalpha():
            self._key_press(k.upper())

    def _key_press(self, key):
        # Block if timer not yet started
        if self.timer_minutes > 0 and not self._timer_running and self._game_start_time is None:
            self._show_toast("Press ▶ Start Timer to begin!", 1800)
            return
        if self.game_over or self.answer_revealed:
            return
        # In 2-player, skip if active player is already done
        if self.player_mode == "2player" and self.p_done[self.active]:
            return
        if key == "⌫":
            self._do_backspace()
        elif key == "ENTER":
            self._do_submit()
        elif len(key) == 1 and key.isalpha():
            self._do_type(key.upper())

    def _do_type(self, letter):
        if self.cur_col >= self.word_length:
            return
        self.cur_guess.append(letter)
        self.cur_col += 1
        self._paint_typing()

    def _do_backspace(self):
        if self.cur_col == 0:
            return
        self.cur_col -= 1
        self.cur_guess.pop()
        self._paint_typing()

    # ═══════════════════════════════════════════════════════════════════
    #  SUBMIT & EVALUATE
    # ═══════════════════════════════════════════════════════════════════

    def _do_submit(self):
        if self.cur_col < self.word_length:
            self._shake_row(self.active, self.p_rows[self.active])
            self._show_toast("Not enough letters")
            return

        idx   = self.active
        guess = "".join(self.cur_guess).upper()
        if guess.lower() not in ALL_VALID:
            self._shake_row(idx, self.p_rows[idx])
            self._show_toast("Not in word list")
            return

        if self.hard_mode:
            err = self._hard_mode_check(guess, idx)
            if err:
                self._shake_row(idx, self.p_rows[idx])
                self._show_toast(err)
                return

        result = self._evaluate(guess)
        row    = self.p_rows[idx]
        self.p_grid[idx].append((guess, result))

        for i, (ltr, res) in enumerate(zip(guess, result)):
            if res == "correct":
                self.p_hard_hints[idx].append(("correct", i, ltr))
            elif res == "present":
                self.p_hard_hints[idx].append(("present", -1, ltr))

        # Animate flip, then resolve
        self._flip_row(idx, row, guess, result,
                       on_done=lambda: self._after_flip(idx, guess, result, row))

    def _evaluate(self, guess):
        result = ["absent"] * self.word_length
        pool   = list(self.secret)
        for i in range(self.word_length):
            if guess[i] == pool[i]:
                result[i] = "correct"
                pool[i]   = None
        for i in range(self.word_length):
            if result[i] != "correct" and guess[i] in pool:
                result[i] = "present"
                pool[pool.index(guess[i])] = None
        return result

    def _hard_mode_check(self, guess, idx):
        for kind, pos, ltr in self.p_hard_hints[idx]:
            if kind == "correct" and guess[pos] != ltr:
                return f"Position {pos+1} must be '{ltr}'"
            if kind == "present" and ltr not in guess:
                return f"Must use '{ltr}'"
        return None

    def _after_flip(self, idx, guess, result, row):
        self._update_keyboard(guess, result, idx)
        self.p_rows[idx] += 1

        won = all(r == "correct" for r in result)
        if won:
            self.p_won[idx]  = True
            self.p_done[idx] = True
            self.p_elapsed[idx] = self._elapsed()
            msgs = ["Genius! 🧠","Magnificent! ✨","Impressive! 🎯",
                    "Splendid! 🌟","Great! 👏","Phew! 😅"]
            self._show_toast(msgs[min(row, 5)], 2200)
            self._bounce_row(idx, row)
        elif self.p_rows[idx] >= ROWS:
            self.p_done[idx] = True
            self.p_elapsed[idx] = self._elapsed()

        # Reset typing buffer
        self.cur_guess = []
        self.cur_col   = 0

        if self.player_mode == "solo":
            if won:
                elapsed  = self._elapsed()
                accuracy = self._accuracy_for(0)
                self._stop_timer()
                self.game_over = True
                self.dm.record_win(row + 1, elapsed, accuracy)
                self._mark_daily()
                self.after(2400, lambda: self._end_dialog())
            elif self.p_done[0]:
                self._stop_timer()
                self.game_over = True
                self.dm.record_loss()
                self._mark_daily()
                self.after(500, lambda: self._end_dialog())
            # Otherwise continue same player next row
        else:
            # 2-player alternating
            if self.p_done[0] and self.p_done[1]:
                self._stop_timer()
                self.game_over = True
                # Record for both
                for i in range(2):
                    if self.p_won[i]:
                        self.dm.record_win(self.p_rows[i], self.p_elapsed[i],
                                           self._accuracy_for(i))
                    else:
                        self.dm.record_loss()
                self._mark_daily()
                self.after(800, lambda: self._end_dialog())
            else:
                # Switch to the other player if they're not done
                # If the other is done, stay on current (they can keep going)
                other = 1 - idx
                if not self.p_done[other]:
                    self.active = other
                # else active stays same
                self.after(300, self._refresh_turn_banner)
                self.after(300, self._refresh_keyboard_for_active)

    def _mark_daily(self):
        if self.game_mode == "daily":
            self.dm.set(datetime.date.today().isoformat(), "stats", "daily_date")
            self.dm.set(True, "stats", "daily_done")

    # ═══════════════════════════════════════════════════════════════════
    #  COLOURS & KEYBOARD
    # ═══════════════════════════════════════════════════════════════════

    def _color_map(self):
        if self.high_contrast:
            return {"correct":self.T["hc_c"],"present":self.T["hc_p"],"absent":self.T["absent"]}
        return {"correct":self.T["correct"],"present":self.T["present"],"absent":self.T["absent"]}

    def _update_keyboard(self, guess, result, idx):
        pri = {"correct":3,"present":2,"absent":1}
        cm  = self._color_map()
        for ltr, res in zip(guess, result):
            if pri.get(res,0) > pri.get(self.p_key_states[idx].get(ltr,""),0):
                self.p_key_states[idx][ltr] = res

    def _refresh_keyboard_for_active(self):
        """Repaint keyboard colours to reflect the active player's key states."""
        idx = self.active
        cm  = self._color_map()
        for ltr, btn in self.key_btns.items():
            state = self.p_key_states[idx].get(ltr)
            if state:
                btn.config(bg=cm[state], fg="#ffffff", activebackground=cm[state])
            else:
                btn.config(bg=self.T["key_bg"], fg=self.T["fg"],
                           activebackground=self.T["border"])

    # ═══════════════════════════════════════════════════════════════════
    #  ANIMATIONS
    # ═══════════════════════════════════════════════════════════════════

    def _flip_row(self, idx, row, guess, result, on_done=None):
        cm  = self._color_map()
        cs  = self._cell_size(idx)
        fsz = max(10, cs // 2)
        cv  = self.canvas_p[idx]

        def do_col(c):
            if c >= self.word_length:
                if on_done: on_done()
                return
            rect,x1,y1,x2,y2 = self.cells_p[idx][(row,c)]
            color = cm[result[c]]
            cy    = (y1+y2)//2
            steps = 5

            def shrink(s):
                if s >= steps:
                    cv.coords(rect, x1, cy-1, x2, cy+1)
                    cv.itemconfig(rect, fill=color, outline=color)
                    cv.itemconfig(self.letters_p[idx][(row,c)],
                        text=guess[c], fill="#ffffff", font=("Courier",fsz,"bold"))
                    expand(0); return
                frac = s/steps
                cv.coords(rect, x1, y1+(cy-y1)*frac, x2, y2-(y2-cy)*frac)
                self.after(50, lambda: shrink(s+1))

            def expand(s):
                if s >= steps:
                    cv.coords(rect, x1, y1, x2, y2)
                    self.after(50, lambda: do_col(c+1)); return
                frac = s/steps
                cv.coords(rect, x1, cy-(cy-y1)*frac, x2, cy+(y2-cy)*frac)
                self.after(50, lambda: expand(s+1))

            shrink(0)
        do_col(0)

    def _shake_row(self, idx, row):
        offsets = [8,-8,6,-6,4,-4,2,-2,0]
        orig    = {}
        cv      = self.canvas_p[idx]
        for c in range(self.word_length):
            _,x1,y1,x2,y2 = self.cells_p[idx].get((row,c),(None,0,0,0,0))
            orig[c] = (x1,y1,x2,y2)

        def step(i):
            if i >= len(offsets):
                for c in range(self.word_length):
                    x1,y1,x2,y2 = orig[c]
                    rect,*_ = self.cells_p[idx].get((row,c),(None,0,0,0,0))
                    if rect:
                        cv.coords(rect,x1,y1,x2,y2)
                        cv.coords(self.letters_p[idx][(row,c)],(x1+x2)//2,(y1+y2)//2)
                return
            dx = offsets[i]
            for c in range(self.word_length):
                x1,y1,x2,y2 = orig[c]
                rect,*_ = self.cells_p[idx].get((row,c),(None,0,0,0,0))
                if rect:
                    cv.coords(rect,x1+dx,y1,x2+dx,y2)
                    cv.coords(self.letters_p[idx][(row,c)],(x1+x2)//2+dx,(y1+y2)//2)
            self.after(45, lambda: step(i+1))
        step(0)

    def _bounce_row(self, idx, row):
        total = 12
        cv    = self.canvas_p[idx]

        def step(c, s):
            if c >= self.word_length: return
            if s > total:
                self.after(80, lambda: step(c+1,0)); return
            rect,x1,y1,x2,y2 = self.cells_p[idx].get((row,c),(None,0,0,0,0))
            if rect:
                dy = int(-12*math.sin(math.pi*s/total))
                cv.coords(rect,x1,y1+dy,x2,y2+dy)
                cv.coords(self.letters_p[idx][(row,c)],(x1+x2)//2,(y1+y2)//2+dy)
            self.after(40, lambda: step(c,s+1))
        step(0,0)

    # ═══════════════════════════════════════════════════════════════════
    #  TOAST
    # ═══════════════════════════════════════════════════════════════════

    def _show_toast(self, msg, ms=1800):
        self.var_toast.set(msg)
        self.lbl_toast.config(bg=self.T["toast_bg"], fg=self.T["toast_fg"])
        self.lbl_toast.pack(expand=True)
        if hasattr(self,"_toast_job"):
            try: self.after_cancel(self._toast_job)
            except Exception: pass
        self._toast_job = self.after(ms, self._hide_toast)

    def _hide_toast(self):
        self.var_toast.set("")
        self.lbl_toast.pack_forget()

    # ═══════════════════════════════════════════════════════════════════
    #  HINT
    # ═══════════════════════════════════════════════════════════════════

    def _use_hint(self):
        if self.game_over or self.answer_revealed:
            self._show_toast("Game is over!"); return
        idx = self.active
        if self.p_hint_count[idx] <= 0:
            self._show_toast("No hints left!"); return
        known   = {pos for kind,pos,ltr in self.p_hard_hints[idx] if kind=="correct"}
        unknown = [i for i in range(self.word_length) if i not in known]
        if not unknown:
            self._show_toast("No more hints!"); return
        pos    = random.choice(unknown)
        letter = self.secret[pos]
        self.p_hint_count[idx] -= 1
        name   = self.p1_name if idx == 0 else self.p2_name
        self.btn_hint.config(text=f"💡 Hint ({self.p_hint_count[idx]} left)")
        self._show_toast(f"💡 {name}: pos {pos+1} = '{letter}'", 3500)

    # ═══════════════════════════════════════════════════════════════════
    #  SHARE
    # ═══════════════════════════════════════════════════════════════════

    def _share(self):
        if not self.p_grid[0]:
            self._show_toast("Nothing to share yet!"); return
        em = {"correct":"🟩","present":"🟨","absent":"⬛"}
        if self.high_contrast:
            em = {"correct":"🟧","present":"🟦","absent":"⬛"}
        lines = [f"Wordle Ultimate — {self.word_length} letters",
                 f"{'Daily' if self.game_mode=='daily' else 'Random'} · {self.difficulty.capitalize()}",""]
        if self.player_mode == "2player":
            lines.append(f"--- {self.p1_name} ---")
            for g,r in self.p_grid[0]:
                lines.append("".join(em[x] for x in r))
            lines.append(f"--- {self.p2_name} ---")
            for g,r in self.p_grid[1]:
                lines.append("".join(em[x] for x in r))
        else:
            for g,r in self.p_grid[0]:
                lines.append("".join(em[x] for x in r))
        self.clipboard_clear()
        self.clipboard_append("\n".join(lines))
        self._show_toast("Copied to clipboard! 📋", 2000)

    # ═══════════════════════════════════════════════════════════════════
    #  REVEAL ANSWER
    # ═══════════════════════════════════════════════════════════════════

    def _reveal_answer(self):
        if self.game_over or self.answer_revealed:
            return
        dlg = tk.Toplevel(self)
        dlg.title("Reveal Answer?")
        dlg.configure(bg=self.T["bg"])
        dlg.resizable(False, False)
        dlg.grab_set(); dlg.transient(self)

        tk.Label(dlg, text="👁  Reveal the Answer?",
            font=("Courier",15,"bold"), bg=self.T["bg"], fg=self.T["warn"]
            ).pack(pady=(20,6), padx=24)
        tk.Label(dlg,
            text="This will show the word and end the game.\nYou cannot continue after this.",
            font=("Courier",10), justify="center",
            bg=self.T["bg"], fg=self.T["fg"]).pack(padx=24, pady=4)

        bf = tk.Frame(dlg, bg=self.T["bg"])
        bf.pack(pady=(10,18))

        def do_reveal():
            dlg.destroy(); self._do_reveal()

        tk.Button(bf, text="Yes, Reveal",
            font=("Courier",11,"bold"), bg=self.T["warn"], fg="#ffffff",
            relief="flat", bd=0, cursor="hand2", command=do_reveal
            ).pack(side="left", padx=8, ipadx=12, ipady=6)
        tk.Button(bf, text="Keep Playing",
            font=("Courier",11,"bold"), bg=self.T["key_bg"], fg=self.T["fg"],
            relief="flat", bd=0, cursor="hand2", command=dlg.destroy
            ).pack(side="left", padx=8, ipadx=12, ipady=6)

        dlg.update_idletasks()
        x = self.winfo_x()+(self.winfo_width()-dlg.winfo_width())//2
        y = self.winfo_y()+(self.winfo_height()-dlg.winfo_height())//2
        dlg.geometry(f"+{x}+{y}")

    def _do_reveal(self):
        self._stop_timer()
        self.answer_revealed = True
        self.game_over       = True
        self.dm.record_loss()

        cm  = self._color_map()
        # Paint the secret word in green on each canvas at the active row
        for idx in range(len(self.canvas_p)):
            row = self.p_rows[idx]
            if row >= ROWS:
                row = ROWS - 1
            cv  = self.canvas_p[idx]
            cs  = self._cell_size(idx)
            fsz = max(10, cs // 2)
            for c in range(self.word_length):
                if (row,c) in self.cells_p[idx]:
                    rect,x1,y1,x2,y2 = self.cells_p[idx][(row,c)]
                    cv.itemconfig(rect, fill=self.T["correct"], outline=self.T["correct"])
                    cv.itemconfig(self.letters_p[idx][(row,c)],
                        text=self.secret[c], fill="#ffffff", font=("Courier",fsz,"bold"))

        self._show_toast(f"The word was: {self.secret}", 5000)
        self.after(1200, self._reveal_end_dialog)

    def _reveal_end_dialog(self):
        dlg = tk.Toplevel(self)
        dlg.title("Answer Revealed")
        dlg.configure(bg=self.T["bg"])
        dlg.resizable(False, False)
        dlg.grab_set(); dlg.transient(self)

        tk.Label(dlg, text="👁  The Answer Was:",
            font=("Courier",13,"bold"), bg=self.T["bg"], fg=self.T["fg2"]).pack(pady=(20,4))
        tk.Label(dlg, text=self.secret,
            font=("Courier",36,"bold"), bg=self.T["bg"], fg=self.T["correct"]).pack(pady=4)

        defn = DEFINITIONS.get(self.secret.lower())
        if defn:
            tk.Frame(dlg,height=1,bg=self.T["sep"]).pack(fill="x",padx=20,pady=6)
            tk.Label(dlg,text="📖  Definition:",font=("Courier",9,"bold"),
                bg=self.T["bg"],fg=self.T["fg2"]).pack(anchor="w",padx=24)
            tk.Label(dlg,text=defn,font=("Courier",10),wraplength=320,
                justify="left",bg=self.T["bg"],fg=self.T["fg"]).pack(padx=24,pady=(2,8))

        tk.Label(dlg, text="Start a new game to keep playing.",
            font=("Courier",9), bg=self.T["bg"], fg=self.T["fg2"]).pack(padx=20, pady=4)
        tk.Frame(dlg,height=1,bg=self.T["sep"]).pack(fill="x",padx=20,pady=6)
        tk.Button(dlg, text="🔄  New Game",
            font=("Courier",11,"bold"), bg=self.T["btn"], fg="#ffffff",
            relief="flat", bd=0, cursor="hand2",
            command=lambda:[dlg.destroy(),self._new_game()]
            ).pack(pady=(0,18), ipadx=20, ipady=7)

        dlg.update_idletasks()
        x = self.winfo_x()+(self.winfo_width()-dlg.winfo_width())//2
        y = self.winfo_y()+(self.winfo_height()-dlg.winfo_height())//2
        dlg.geometry(f"+{x}+{y}")

    # ═══════════════════════════════════════════════════════════════════
    #  END DIALOG
    # ═══════════════════════════════════════════════════════════════════

    def _end_dialog(self):
        if self.player_mode == "2player":
            self._show_2player_result()
            return

        # Solo
        won      = self.p_won[0]
        elapsed  = self.p_elapsed[0] if self.p_elapsed[0] else self._elapsed()
        accuracy = self._accuracy_for(0)
        attempts = self.p_rows[0]

        dlg = tk.Toplevel(self)
        dlg.title("🎉 You Won!" if won else "Game Over")
        dlg.configure(bg=self.T["bg"])
        dlg.resizable(False, False)
        dlg.grab_set(); dlg.transient(self)

        if won:
            tk.Label(dlg, text="🎉  You Got It!",
                font=("Courier",20,"bold"), bg=self.T["bg"], fg=self.T["correct"]
                ).pack(pady=(20,4))
            tk.Label(dlg, text=f"Solved in {attempts} {'guess' if attempts==1 else 'guesses'}",
                font=("Courier",13), bg=self.T["bg"], fg=self.T["fg"]).pack(padx=24,pady=4)
        else:
            tk.Label(dlg, text="😞  Better Luck Next Time!",
                font=("Courier",17,"bold"), bg=self.T["bg"], fg="#e74c3c").pack(pady=(20,4))
            tk.Label(dlg, text="The word was:",
                font=("Courier",11), bg=self.T["bg"], fg=self.T["fg2"]).pack()
            tk.Label(dlg, text=self.secret,
                font=("Courier",28,"bold"), bg=self.T["bg"], fg=self.T["fg"]).pack(pady=4)

        # Time + Accuracy
        tk.Frame(dlg,height=1,bg=self.T["sep"]).pack(fill="x",padx=20,pady=4)
        sf = tk.Frame(dlg,bg=self.T["bg"]); sf.pack(pady=2)
        mins,secs = divmod(int(elapsed),60)
        time_str  = f"{mins:02d}:{secs:02d}" if elapsed > 0 else "--:--"
        for val,lbl in [(time_str,"Time"),(f"{accuracy}%","Accuracy")]:
            f2 = tk.Frame(sf,bg=self.T["bg"]); f2.pack(side="left",padx=18)
            tk.Label(f2,text=val,font=("Courier",20,"bold"),
                bg=self.T["bg"],fg=self.T["fg"]).pack()
            tk.Label(f2,text=lbl,font=("Courier",9),
                bg=self.T["bg"],fg=self.T["fg2"]).pack()

        defn = DEFINITIONS.get(self.secret.lower())
        if defn:
            tk.Frame(dlg,height=1,bg=self.T["sep"]).pack(fill="x",padx=20,pady=6)
            tk.Label(dlg,text="📖  Definition:",font=("Courier",9,"bold"),
                bg=self.T["bg"],fg=self.T["fg2"]).pack(anchor="w",padx=24)
            tk.Label(dlg,text=defn,font=("Courier",10),wraplength=320,
                justify="left",bg=self.T["bg"],fg=self.T["fg"]).pack(padx=24,pady=(2,8))

        if won:
            tk.Frame(dlg,height=1,bg=self.T["sep"]).pack(fill="x",padx=20,pady=4)
            tk.Label(dlg,text="Enter name for leaderboard:",
                font=("Courier",10),bg=self.T["bg"],fg=self.T["fg"]).pack(padx=24,pady=(6,2))
            name_var = tk.StringVar()
            ent = tk.Entry(dlg,textvariable=name_var,font=("Courier",12),
                bg=self.T["bg2"],fg=self.T["fg"],insertbackground=self.T["fg"],
                relief="flat",highlightthickness=1,highlightcolor=self.T["border"],
                highlightbackground=self.T["border"])
            ent.pack(padx=30,ipady=5,fill="x"); ent.focus_set()

            def save_score():
                name = name_var.get().strip() or "Anonymous"
                self.dm.add_leaderboard(name,attempts,self.secret,
                    self.word_length,self.difficulty,elapsed,accuracy,"Solo")
                self._show_toast("Score saved! 🏆",2000); dlg.destroy()
            ent.bind("<Return>",lambda e:save_score())
            tk.Button(dlg,text="💾  Save Score",font=("Courier",11,"bold"),
                bg=self.T["btn"],fg="#ffffff",relief="flat",bd=0,cursor="hand2",
                command=save_score).pack(pady=8,ipadx=16,ipady=6)

        tk.Frame(dlg,height=1,bg=self.T["sep"]).pack(fill="x",padx=20,pady=4)
        bf = tk.Frame(dlg,bg=self.T["bg"]); bf.pack(pady=(4,16))
        tk.Button(bf,text="📊 Stats",font=("Courier",10,"bold"),
            bg=self.T["key_bg"],fg=self.T["fg"],relief="flat",bd=0,cursor="hand2",
            command=lambda:[dlg.destroy(),self._show_stats()]
            ).pack(side="left",padx=5,ipadx=8,ipady=6)
        tk.Button(bf,text="📋 Share",font=("Courier",10,"bold"),
            bg=self.T["key_bg"],fg=self.T["fg"],relief="flat",bd=0,cursor="hand2",
            command=lambda:[self._share(),dlg.lift()]
            ).pack(side="left",padx=5,ipadx=8,ipady=6)
        tk.Button(bf,text="🔄 New Game",font=("Courier",10,"bold"),
            bg=self.T["btn"],fg="#ffffff",relief="flat",bd=0,cursor="hand2",
            command=lambda:[dlg.destroy(),self._new_game()]
            ).pack(side="left",padx=5,ipadx=10,ipady=6)

        dlg.update_idletasks()
        x = self.winfo_x()+(self.winfo_width()-dlg.winfo_width())//2
        y = self.winfo_y()+(self.winfo_height()-dlg.winfo_height())//2
        dlg.geometry(f"+{x}+{y}")

    # ── 2-player result ────────────────────────────────────────────────
    def _show_2player_result(self):
        dlg = tk.Toplevel(self)
        dlg.title("2-Player Results")
        dlg.configure(bg=self.T["bg"])
        dlg.resizable(False, False)
        dlg.grab_set(); dlg.transient(self)

        tk.Label(dlg,text="👥  2-PLAYER RESULTS",font=("Courier",17,"bold"),
            bg=self.T["bg"],fg=self.T["fg"]).pack(pady=(18,4))
        tk.Label(dlg,text=f"Word: {self.secret}",font=("Courier",14,"bold"),
            bg=self.T["bg"],fg=self.T["correct"]).pack(pady=(0,8))
        tk.Frame(dlg,height=1,bg=self.T["sep"]).pack(fill="x",padx=20,pady=4)

        colors = [self.T["p1_fg"], self.T["p2_fg"]]
        bgs    = [self.T["p1_bg"], self.T["p2_bg"]]
        names  = [self.p1_name, self.p2_name]

        for i in range(2):
            won      = self.p_won[i]
            rows_used = self.p_rows[i]
            elapsed  = self.p_elapsed[i] if self.p_elapsed[i] else self._elapsed()
            accuracy = self._accuracy_for(i)
            att_str  = str(rows_used) if won else "X"
            mins,secs = divmod(int(elapsed),60)
            time_str  = f"{mins:02d}:{secs:02d}" if elapsed > 0 else "--:--"

            pf = tk.Frame(dlg,bg=bgs[i],relief="flat",bd=0)
            pf.pack(fill="x",padx=20,pady=4)
            tk.Label(pf,text=f"🎮  {names[i]}  {'✅ WON' if won else '❌ LOST'}",
                font=("Courier",12,"bold"),bg=bgs[i],fg=colors[i]).pack(anchor="w",padx=12,pady=(8,2))
            sf2 = tk.Frame(pf,bg=bgs[i]); sf2.pack(padx=12,pady=(0,8))
            for val,lbl in [(att_str,"Guesses"),(time_str,"Time"),(f"{accuracy}%","Accuracy")]:
                f2 = tk.Frame(sf2,bg=bgs[i]); f2.pack(side="left",padx=14)
                tk.Label(f2,text=val,font=("Courier",18,"bold"),bg=bgs[i],
                    fg=self.T["correct"] if won else self.T["warn"]).pack()
                tk.Label(f2,text=lbl,font=("Courier",8),bg=bgs[i],fg=self.T["fg2"]).pack()

        # Winner
        tk.Frame(dlg,height=1,bg=self.T["sep"]).pack(fill="x",padx=20,pady=8)
        winner_text, winner_color = self._determine_winner()
        tk.Label(dlg,text=winner_text,font=("Courier",14,"bold"),
            bg=self.T["bg"],fg=winner_color).pack(pady=4)

        # Save scores
        tk.Frame(dlg,height=1,bg=self.T["sep"]).pack(fill="x",padx=20,pady=4)
        tk.Label(dlg,text="Save winning scores to leaderboard:",
            font=("Courier",10,"bold"),bg=self.T["bg"],fg=self.T["fg"]
            ).pack(anchor="w",padx=24,pady=(4,2))

        for i in range(2):
            if self.p_won[i]:
                elapsed  = self.p_elapsed[i] if self.p_elapsed[i] else 0.0
                accuracy = self._accuracy_for(i)
                rows_used = self.p_rows[i]
                name_i   = names[i]
                def save_p(n=name_i,at=rows_used,el=elapsed,ac=accuracy):
                    self.dm.add_leaderboard(n,at,self.secret,self.word_length,
                        self.difficulty,el,ac,"2-Player")
                    self._show_toast(f"{n}'s score saved! 🏆",2000)
                tk.Button(dlg,text=f"💾  Save {names[i]}'s Score",
                    font=("Courier",10,"bold"),bg=self.T["btn"],fg="#ffffff",
                    relief="flat",bd=0,cursor="hand2",command=save_p
                    ).pack(pady=3,ipadx=10,ipady=5)

        bf = tk.Frame(dlg,bg=self.T["bg"]); bf.pack(pady=(8,18))
        tk.Button(bf,text="📊 Stats",font=("Courier",10,"bold"),
            bg=self.T["key_bg"],fg=self.T["fg"],relief="flat",bd=0,cursor="hand2",
            command=lambda:[dlg.destroy(),self._show_stats()]
            ).pack(side="left",padx=5,ipadx=8,ipady=6)
        tk.Button(bf,text="🔄  New Game",font=("Courier",10,"bold"),
            bg=self.T["btn"],fg="#ffffff",relief="flat",bd=0,cursor="hand2",
            command=lambda:[dlg.destroy(),self._new_game()]
            ).pack(side="left",padx=5,ipadx=10,ipady=6)

        dlg.update_idletasks()
        x = self.winfo_x()+(self.winfo_width()-dlg.winfo_width())//2
        y = self.winfo_y()+(self.winfo_height()-dlg.winfo_height())//2
        dlg.geometry(f"+{x}+{y}")

    def _determine_winner(self):
        c1, c2 = self.T["p1_fg"], self.T["p2_fg"]
        n1, n2 = self.p1_name, self.p2_name
        w1, w2 = self.p_won[0], self.p_won[1]

        if w1 and not w2: return f"🏆  {n1} Wins!", c1
        if w2 and not w1: return f"🏆  {n2} Wins!", c2
        if not w1 and not w2: return "😞  Neither solved it — draw!", self.T["fg2"]

        # Both won
        a1, a2 = self.p_rows[0], self.p_rows[1]
        if a1 < a2: return f"🏆  {n1} Wins! (fewer guesses)", c1
        if a2 < a1: return f"🏆  {n2} Wins! (fewer guesses)", c2
        t1, t2 = self.p_elapsed[0], self.p_elapsed[1]
        if t1 < t2: return f"🏆  {n1} Wins! (faster)", c1
        if t2 < t1: return f"🏆  {n2} Wins! (faster)", c2
        return "🤝  Perfect tie!", self.T["correct"]

    # ═══════════════════════════════════════════════════════════════════
    #  NEW GAME
    # ═══════════════════════════════════════════════════════════════════

    def _new_game(self):
        self._stop_timer()
        self._init_game_state()
        self._build_grid_canvases()
        self._build_keyboard()
        self._apply_theme()
        self._update_mode_label()
        self._refresh_timer_bar()
        self._refresh_turn_banner()
        self.btn_hint.config(text="💡 Hint (1 left)")
        self._hide_toast()
        self.after(100, self._redraw_all)

    def _update_mode_label(self):
        parts = []
        parts.append("📅 DAILY" if self.game_mode=="daily"
                     else f"🎲 {self.word_length}-LETTER RANDOM")
        parts.append("🔴 HARD" if self.difficulty=="hard" else "🟢 EASY")
        if self.hard_mode: parts.append("⚡ HARD MODE")
        if self.player_mode=="2player": parts.append("👥 2-PLAYER")
        if self.timer_minutes > 0: parts.append(f"⏱ {self.timer_minutes}min")
        self.var_mode.set("  ·  ".join(parts))

    # ═══════════════════════════════════════════════════════════════════
    #  STATISTICS
    # ═══════════════════════════════════════════════════════════════════

    def _show_stats(self):
        s   = self.dm.get("stats")
        dlg = tk.Toplevel(self)
        dlg.title("Statistics")
        dlg.configure(bg=self.T["bg"])
        dlg.resizable(False, False)
        dlg.grab_set(); dlg.transient(self)

        tk.Label(dlg,text="📊  STATISTICS",font=("Courier",17,"bold"),
            bg=self.T["bg"],fg=self.T["fg"]).pack(pady=(20,8))

        sf = tk.Frame(dlg,bg=self.T["bg"]); sf.pack(pady=4,padx=20)
        played = s["played"]; won = s["won"]
        pct    = round(100*won/played) if played else 0
        for val,lbl in [(played,"Played"),(pct,"Win %"),
                         (s["streak"],"Streak"),(s["max_streak"],"Best")]:
            f = tk.Frame(sf,bg=self.T["bg"]); f.pack(side="left",padx=14)
            tk.Label(f,text=str(val),font=("Courier",26,"bold"),
                bg=self.T["bg"],fg=self.T["fg"]).pack()
            tk.Label(f,text=lbl,font=("Courier",9),
                bg=self.T["bg"],fg=self.T["fg2"]).pack()

        tk.Frame(dlg,height=1,bg=self.T["sep"]).pack(fill="x",padx=20,pady=8)
        tf = tk.Frame(dlg,bg=self.T["bg"]); tf.pack(pady=2)

        best_t = s.get("best_time_seconds",0)
        bm,bs  = divmod(best_t,60)
        best_str  = f"{bm:02d}:{bs:02d}" if best_t > 0 else "--:--"
        total_t   = s.get("total_time_seconds",0)
        tm2,ts2   = divmod(total_t,60)
        total_str = f"{tm2:02d}:{ts2:02d}" if total_t > 0 else "--:--"
        avg_acc   = round(s.get("total_accuracy",0.0),1)

        for val,lbl in [(best_str,"Best Time"),(total_str,"Total Time"),(f"{avg_acc}%","Avg Accuracy")]:
            f = tk.Frame(tf,bg=self.T["bg"]); f.pack(side="left",padx=12)
            tk.Label(f,text=val,font=("Courier",18,"bold"),
                bg=self.T["bg"],fg=self.T["correct"]).pack()
            tk.Label(f,text=lbl,font=("Courier",8),
                bg=self.T["bg"],fg=self.T["fg2"]).pack()

        tk.Frame(dlg,height=1,bg=self.T["sep"]).pack(fill="x",padx=20,pady=10)
        tk.Label(dlg,text="GUESS DISTRIBUTION",font=("Courier",11,"bold"),
            bg=self.T["bg"],fg=self.T["fg"]).pack()

        dist  = s["distribution"]
        max_v = max((dist.get(str(i),0) for i in range(1,7)),default=1)
        max_v = max(max_v,1)
        for i in range(1,7):
            v   = dist.get(str(i),0)
            rf  = tk.Frame(dlg,bg=self.T["bg"]); rf.pack(fill="x",padx=24,pady=3)
            tk.Label(rf,text=str(i),font=("Courier",11,"bold"),width=2,
                bg=self.T["bg"],fg=self.T["fg"]).pack(side="left")
            bw   = max(30,int(220*v/max_v))
            bcol = self.T["correct"] if v>0 and v==max_v else self.T["key_bg"]
            bar  = tk.Frame(rf,bg=bcol,width=bw,height=22)
            bar.pack(side="left",padx=4); bar.pack_propagate(False)
            tk.Label(bar,text=str(v),font=("Courier",10,"bold"),
                bg=bcol,fg="#ffffff").pack(side="right",padx=5)

        if self.game_mode=="daily":
            tk.Frame(dlg,height=1,bg=self.T["sep"]).pack(fill="x",padx=20,pady=8)
            now      = datetime.datetime.now()
            tomorrow = (now+datetime.timedelta(days=1)).replace(hour=0,minute=0,second=0,microsecond=0)
            diff     = tomorrow-now
            h_,m_    = diff.seconds//3600,(diff.seconds%3600)//60
            tk.Label(dlg,text=f"⏰  Next daily in: {h_:02d}h {m_:02d}m",
                font=("Courier",10),bg=self.T["bg"],fg=self.T["fg2"]).pack(pady=4)

        tk.Button(dlg,text="Close",font=("Courier",10,"bold"),
            bg=self.T["key_bg"],fg=self.T["fg"],relief="flat",bd=0,cursor="hand2",
            command=dlg.destroy).pack(pady=14,ipadx=20,ipady=6)

        dlg.update_idletasks()
        x = self.winfo_x()+(self.winfo_width()-dlg.winfo_width())//2
        y = self.winfo_y()+(self.winfo_height()-dlg.winfo_height())//2
        dlg.geometry(f"+{x}+{y}")

    # ═══════════════════════════════════════════════════════════════════
    #  LEADERBOARD
    # ═══════════════════════════════════════════════════════════════════

    def _show_leaderboard(self):
        lb  = self.dm.get("leaderboard")
        dlg = tk.Toplevel(self)
        dlg.title("Leaderboard 🏆")
        dlg.configure(bg=self.T["bg"])
        dlg.resizable(False, False)
        dlg.grab_set(); dlg.transient(self)

        tk.Label(dlg,text="🏆  LEADERBOARD",font=("Courier",17,"bold"),
            bg=self.T["bg"],fg=self.T["fg"]).pack(pady=(16,4))
        tk.Frame(dlg,height=1,bg=self.T["sep"]).pack(fill="x",padx=20,pady=4)

        if not lb:
            tk.Label(dlg,text="No scores yet!\n\nWin a game to appear here.",
                font=("Courier",11),bg=self.T["bg"],fg=self.T["fg2"],
                justify="center").pack(pady=24)
        else:
            hf = tk.Frame(dlg,bg=self.T["bg2"]); hf.pack(fill="x",padx=20,pady=(0,2))
            for w,txt in [(3,"#"),(12,"Name"),(6,"Word"),(4,"Att"),
                           (7,"Time"),(6,"Acc%"),(7,"Mode"),(11,"Date")]:
                tk.Label(hf,text=txt,width=w,font=("Courier",8,"bold"),
                    bg=self.T["bg2"],fg=self.T["fg2"],anchor="w").pack(side="left",padx=2)

            medals = {1:"🥇",2:"🥈",3:"🥉"}
            for rank,e in enumerate(lb[:20],1):
                row_bg = self.T["bg"] if rank%2==0 else self.T["bg2"]
                rf     = tk.Frame(dlg,bg=row_bg); rf.pack(fill="x",padx=20)
                acc_str = str(e.get("accuracy","?"))+"%"
                for w,txt in [
                    (3,  medals.get(rank,f"{rank}.")),
                    (12, e["name"][:11]),
                    (6,  e["word"][:6]),
                    (4,  str(e["attempts"])),
                    (7,  e.get("time","--:--")),
                    (6,  acc_str),
                    (7,  e.get("player","Solo")[:7]),
                    (11, e["date"]),
                ]:
                    tk.Label(rf,text=txt,width=w,font=("Courier",8),
                        bg=row_bg,fg=self.T["fg"],anchor="w").pack(side="left",padx=2,pady=1)

        tk.Frame(dlg,height=1,bg=self.T["sep"]).pack(fill="x",padx=20,pady=8)
        bf = tk.Frame(dlg,bg=self.T["bg"]); bf.pack(pady=(0,14))

        if lb:
            def clear():
                self.dm.data["leaderboard"]=[]; self.dm.save()
                dlg.destroy(); self._show_toast("Leaderboard cleared")
            tk.Button(bf,text="🗑  Clear All",font=("Courier",10),
                bg="#c0392b",fg="#ffffff",relief="flat",bd=0,cursor="hand2",
                command=clear).pack(side="left",padx=6,ipadx=8,ipady=5)

        tk.Button(bf,text="Close",font=("Courier",10,"bold"),
            bg=self.T["key_bg"],fg=self.T["fg"],relief="flat",bd=0,cursor="hand2",
            command=dlg.destroy).pack(side="left",padx=6,ipadx=14,ipady=5)

        dlg.update_idletasks()
        x = self.winfo_x()+(self.winfo_width()-dlg.winfo_width())//2
        y = self.winfo_y()+(self.winfo_height()-dlg.winfo_height())//2
        dlg.geometry(f"+{x}+{y}")

    # ═══════════════════════════════════════════════════════════════════
    #  SETTINGS
    # ═══════════════════════════════════════════════════════════════════

    def _show_settings(self):
        dlg = tk.Toplevel(self)
        dlg.title("Settings ⚙")
        dlg.configure(bg=self.T["bg"])
        dlg.resizable(False, False)
        dlg.grab_set(); dlg.transient(self)

        tk.Label(dlg,text="⚙  SETTINGS",font=("Courier",17,"bold"),
            bg=self.T["bg"],fg=self.T["fg"]).pack(pady=(16,4))
        tk.Frame(dlg,height=1,bg=self.T["sep"]).pack(fill="x",padx=20,pady=6)

        def section(label):
            tk.Label(dlg,text=label,font=("Courier",10,"bold"),
                bg=self.T["bg"],fg=self.T["fg2"],anchor="w").pack(fill="x",padx=24,pady=(10,2))

        def radio_row(var, options):
            f = tk.Frame(dlg,bg=self.T["bg"]); f.pack(fill="x",padx=24,pady=3)
            for val,lbl in options:
                tk.Radiobutton(f,text=lbl,variable=var,value=val,
                    font=("Courier",11),bg=self.T["bg"],fg=self.T["fg"],
                    selectcolor=self.T["bg2"],
                    activebackground=self.T["bg"],activeforeground=self.T["fg"]
                    ).pack(side="left",padx=8)

        def check_row(var, label):
            f = tk.Frame(dlg,bg=self.T["bg"]); f.pack(fill="x",padx=24,pady=3)
            tk.Checkbutton(f,text=label,variable=var,font=("Courier",11),
                bg=self.T["bg"],fg=self.T["fg"],selectcolor=self.T["bg2"],
                activebackground=self.T["bg"],activeforeground=self.T["fg"]
                ).pack(anchor="w")

        v_theme = tk.StringVar(value=self.theme_name)
        v_hc    = tk.BooleanVar(value=self.high_contrast)
        v_wlen  = tk.IntVar(value=self.word_length)
        v_diff  = tk.StringVar(value=self.difficulty)
        v_hm    = tk.BooleanVar(value=self.hard_mode)
        v_gmode = tk.StringVar(value=self.game_mode)
        v_pmode = tk.StringVar(value=self.player_mode)
        v_timer = tk.IntVar(value=self.timer_minutes)
        v_p1    = tk.StringVar(value=self.p1_name)
        v_p2    = tk.StringVar(value=self.p2_name)

        section("🎨  Theme")
        radio_row(v_theme,[("dark","🌙 Dark"),("light","☀ Light")])

        section("♿  Accessibility")
        check_row(v_hc,"High Contrast Mode  (orange/blue colours)")

        section("🔠  Word Length")
        radio_row(v_wlen,[(4,"4 Letters"),(5,"5 Letters"),(6,"6 Letters")])

        section("🎯  Difficulty")
        radio_row(v_diff,[("easy","🟢 Easy"),("hard","🔴 Hard")])

        section("⚡  Hard Mode")
        check_row(v_hm,"Must reuse all revealed hints in every guess")

        section("🗓  Game Mode")
        radio_row(v_gmode,[("random","🎲 Random"),("daily","📅 Daily")])

        section("👥  Player Mode")
        radio_row(v_pmode,[("solo","🧍 Solo"),("2player","👥 2-Player (alternating)")])

        # Player name fields — always visible, grayed out if solo
        nf = tk.Frame(dlg,bg=self.T["bg"]); nf.pack(fill="x",padx=30,pady=4)
        for lbl_txt, var in [("Player 1 name:", v_p1), ("Player 2 name:", v_p2)]:
            tk.Label(nf,text=lbl_txt,font=("Courier",9),
                bg=self.T["bg"],fg=self.T["fg2"]).pack(anchor="w")
            tk.Entry(nf,textvariable=var,font=("Courier",11),
                bg=self.T["bg2"],fg=self.T["fg"],insertbackground=self.T["fg"],
                relief="flat",highlightthickness=1,
                highlightbackground=self.T["border"]).pack(fill="x",ipady=3,pady=(0,4))

        section("⏱  Timer  (countdown; 0 = no timer)")
        radio_row(v_timer,[(0,"Off"),(5,"5 min"),(10,"10 min"),(15,"15 min")])

        tk.Frame(dlg,height=1,bg=self.T["sep"]).pack(fill="x",padx=20,pady=12)

        def apply_settings():
            self.theme_name    = v_theme.get()
            self.T             = THEMES[self.theme_name]
            self.high_contrast = v_hc.get()
            self.word_length   = v_wlen.get()
            self.difficulty    = v_diff.get()
            self.hard_mode     = v_hm.get()
            self.game_mode     = v_gmode.get()
            self.player_mode   = v_pmode.get()
            self.timer_minutes = v_timer.get()
            self.p1_name       = v_p1.get().strip() or "Player 1"
            self.p2_name       = v_p2.get().strip() or "Player 2"

            s = self.dm.data["settings"]
            s["theme"]         = self.theme_name
            s["high_contrast"] = self.high_contrast
            s["word_length"]   = self.word_length
            s["difficulty"]    = self.difficulty
            s["hard_mode"]     = self.hard_mode
            s["game_mode"]     = self.game_mode
            s["player_mode"]   = self.player_mode
            s["timer_minutes"] = self.timer_minutes
            s["p1_name"]       = self.p1_name
            s["p2_name"]       = self.p2_name
            self.dm.save()
            dlg.destroy()
            self._new_game()

        bf = tk.Frame(dlg,bg=self.T["bg"]); bf.pack(pady=(0,18))
        tk.Button(bf,text="✅  Apply & New Game",font=("Courier",11,"bold"),
            bg=self.T["btn"],fg="#ffffff",relief="flat",bd=0,cursor="hand2",
            command=apply_settings).pack(side="left",padx=8,ipadx=14,ipady=7)
        tk.Button(bf,text="Cancel",font=("Courier",10),
            bg=self.T["key_bg"],fg=self.T["fg"],relief="flat",bd=0,cursor="hand2",
            command=dlg.destroy).pack(side="left",padx=4,ipadx=10,ipady=7)

        dlg.update_idletasks()
        x = self.winfo_x()+(self.winfo_width()-dlg.winfo_width())//2
        y = self.winfo_y()+(self.winfo_height()-dlg.winfo_height())//2
        dlg.geometry(f"+{x}+{y}")

    # ═══════════════════════════════════════════════════════════════════
    #  HELP
    # ═══════════════════════════════════════════════════════════════════

    def _show_help(self):
        dlg = tk.Toplevel(self)
        dlg.title("How to Play")
        dlg.configure(bg=self.T["bg"])
        dlg.grab_set(); dlg.transient(self)

        outer  = tk.Frame(dlg,bg=self.T["bg"]); outer.pack(fill="both",expand=True)
        canvas = tk.Canvas(outer,bg=self.T["bg"],highlightthickness=0,width=420)
        sb     = ttk.Scrollbar(outer,orient="vertical",command=canvas.yview)
        canvas.configure(yscrollcommand=sb.set)
        sb.pack(side="right",fill="y"); canvas.pack(side="left",fill="both",expand=True)
        frame  = tk.Frame(canvas,bg=self.T["bg"])
        win_id = canvas.create_window((0,0),window=frame,anchor="nw")
        frame.bind("<Configure>",lambda e:canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.bind("<Configure>",lambda e:canvas.itemconfig(win_id,width=e.width))
        canvas.bind_all("<MouseWheel>",lambda e:canvas.yview_scroll(int(-1*(e.delta/120)),"units"))

        def H(text,size=13):
            tk.Label(frame,text=text,font=("Courier",size,"bold"),
                bg=self.T["bg"],fg=self.T["fg"],anchor="w").pack(fill="x",padx=20,pady=(14,2))
            tk.Frame(frame,height=1,bg=self.T["sep"]).pack(fill="x",padx=20,pady=(0,6))
        def P(text):
            tk.Label(frame,text=text,font=("Courier",10),bg=self.T["bg"],fg=self.T["fg2"],
                wraplength=380,justify="left",anchor="w").pack(fill="x",padx=20,pady=2)

        tk.Label(frame,text="WORDLE ULTIMATE",font=("Courier",19,"bold"),
            bg=self.T["bg"],fg=self.T["fg"]).pack(pady=(20,4))

        H("2-PLAYER MODE (Alternating Turns)")
        P("• Both players guess the SAME secret word on their OWN side-by-side boards.")
        P("• Player 1 types ONE guess → presses ENTER → result shows on P1's board.")
        P("• Turn switches to Player 2 → they type ONE guess → presses ENTER.")
        P("• This alternates every single guess — not whole games.")
        P("• The first player to solve wins. If both are out of guesses, the one who "
          "used fewer guesses wins (faster time breaks a tie).")
        P("• The keyboard colours always show the CURRENT player's discovered letters.")

        H("TIMER")
        P("• Set 5, 10, or 15 minutes in Settings.")
        P("• A '▶ Start Timer' button appears — typing is BLOCKED until you press it.")
        P("• The countdown is SHARED for both players in 2-player mode.")
        P("• If time runs out, the game ends immediately for everyone.")
        P("• Colour: Green → Amber (last 60s) → Red (last 20s).")

        H("REVEAL ANSWER")
        P("• Click '👁 Reveal Answer' any time to see the secret word.")
        P("• A confirmation dialog prevents accidental presses.")
        P("• Once revealed, the game is over — you cannot continue.")
        P("• Start a New Game to keep playing.")

        H("COLOUR FEEDBACK")
        P("🟩 GREEN — correct letter in the correct position")
        P("🟨 YELLOW — letter is in the word but wrong position")
        P("⬛ GREY — letter is not in the word")

        H("SETTINGS")
        for name,desc in [
            ("Theme","Dark or Light mode"),
            ("High Contrast","Orange/Blue — colour-blind friendly"),
            ("Word Length","4, 5, or 6 letters"),
            ("Difficulty","Easy (common) or Hard (rare) words"),
            ("Hard Mode","Must reuse all revealed letters each guess"),
            ("Game Mode","Random or Daily word"),
            ("Player Mode","Solo or 2-Player alternating"),
            ("Player Names","Customise Player 1 & Player 2 names"),
            ("Timer","Off / 5 / 10 / 15 min countdown"),
        ]:
            f = tk.Frame(frame,bg=self.T["bg"]); f.pack(fill="x",padx=20,pady=1)
            tk.Label(f,text=f"• {name}:",font=("Courier",10,"bold"),
                anchor="w",bg=self.T["bg"],fg=self.T["fg"]).pack(anchor="w")
            tk.Label(f,text=f"  {desc}",font=("Courier",10),
                anchor="w",bg=self.T["bg"],fg=self.T["fg2"]).pack(anchor="w")

        tk.Frame(frame,height=1,bg=self.T["sep"]).pack(fill="x",padx=20,pady=10)
        tk.Button(frame,text="✅  Got it! Let's Play",font=("Courier",12,"bold"),
            bg=self.T["btn"],fg="#ffffff",relief="flat",bd=0,cursor="hand2",
            command=lambda:[canvas.unbind_all("<MouseWheel>"),dlg.destroy()]
            ).pack(pady=(4,20),ipadx=20,ipady=8)

        dlg.update_idletasks()
        x = self.winfo_x()+(self.winfo_width()-440)//2
        y = self.winfo_y()+30
        dlg.geometry(f"440x580+{x}+{y}")

    # ═══════════════════════════════════════════════════════════════════
    #  APPLY THEME
    # ═══════════════════════════════════════════════════════════════════

    def _apply_theme(self):
        t = self.T
        self.configure(bg=t["bg"])
        self.frm_header.configure(bg=t["bg"])
        self.lbl_title.configure(bg=t["bg"],fg=t["fg"])
        self.frm_sep.configure(bg=t["sep"])
        self.lbl_mode.configure(bg=t["bg"],fg=t["fg2"])
        self.frm_toast.configure(bg=t["bg"])
        self.lbl_toast.configure(bg=t["toast_bg"],fg=t["toast_fg"])
        self.frm_grids.configure(bg=t["bg"])
        self.frm_kb.configure(bg=t["bg"])
        self.frm_bot.configure(bg=t["bg"])
        self.frm_timer_bar.configure(bg=t["bg"])
        self.frm_turn.configure(bg=t["bg"])
        self.lbl_timer.configure(bg=t["bg"])
        self.btn_start_timer.configure(bg=t["btn"],fg="#ffffff",
            activebackground=t["btn"],activeforeground="#ffffff")

        for btn in self.frm_header.winfo_children():
            if isinstance(btn,tk.Button):
                btn.configure(bg=t["bg"],fg=t["fg"],
                    activebackground=t["bg2"],activeforeground=t["fg"])

        self.btn_hint.configure(bg=t["bg2"],fg=t["fg"],activebackground=t["bg"])
        self.btn_reveal.configure(bg=t["warn"],fg="#ffffff",activebackground=t["warn"])
        self.btn_share.configure(bg=t["bg2"],fg=t["fg"],activebackground=t["bg"])
        self.btn_new.configure(bg=t["btn"],fg="#ffffff",activebackground=t["btn"])

        self._refresh_keyboard_for_active()
        for rf in self.frm_kb.winfo_children():
            if isinstance(rf,tk.Frame):
                rf.configure(bg=t["bg"])

        # Repaint panel backgrounds
        self._build_grid_canvases()
        self.after(100, self._redraw_all)


# ══════════════════════════════════════════════════════════════════════════════
#  ENTRY POINT
# ══════════════════════════════════════════════════════════════════════════════
if __name__ == "__main__":
    app = WordleApp()
    app.mainloop()