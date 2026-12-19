"""Film clock at 24fps. The entire new overture is before the recording."""
GATE=528
INTRO_A=188
INTRO_B=321
INTRO_C=454
KICK=410
PORTAL_X=17.2
PORTAL_Y=.75
CAST_AT=[(38,'amu_hiB'),(90,'amu_mvB'),(198,'amu_model'),(264,'amu_endB')]
SHOTS={
 'incantation':(1,188,24,'01 白袍与星印',109),
 'keystone':(189,321,23,'02 唤醒魔法门',241),
 'gallop':(322,454,24,'03 从法师到骑士',403),
 'through':(455,528,22,'04 纵身入王国',472)}


EDIT=[(1,38,'白袍走出黑暗','incantation','脚步停下，视线靠向镜头。'),
          (39,79,'嘿，看这！','incantation','法师向观众招手，随后提起法杖。'),
          (80,188,'悬浮的星印','incantation','法杖托起标志与 GPT 6.3 字样，再把它们送向前方。'),
          (189,258,'唤醒魔法门','keystone','宝石点亮花窗，门闩锁紧。'),
          (259,321,'请大家慢慢欣赏吧','keystone','转过脸发出邀请，说完转身。'),
          (322,409,'奔跑中换装','gallop','白袍逐渐收起，胸甲、护腕和头盔在跑动中装上。'),
          (410,454,'撞开门闩','gallop','靴底触碰 COLDPLAY，门开始发亮、开裂、破碎。'),
          (455,GATE,'第一视角穿门','through','镜头跟着骑士俯冲，从港口落在桥心金砖上。')]
