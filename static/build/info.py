tables=re.findall('<table.*?</table>',read('wiki'),re.S)
labels=['Аксессуары','Оружие · общие','Оружие · скорость','Ближний бой','Дальний бой','Магия и призыв']
translations=['Оберегающий Бронированный Защитный Твёрдый Удачливый Точный Угрожающий Злой Шипастый Зазубренный Быстрый Спешный Мимолётный Бойкий Неистовый Бесстрашный Опрометчивый Дикий Тайный','Божественный Превосходный Демонический Неприятный Мощный Сильный Болезненный Ревностный Беспощадный Острый Повреждённый Слабый Дрянной Сломанный','Смертельный Убийственный Проворный Быстрый Мерзкий Ловкий Ленивый Медленный Неповоротливый Раздражающий','Легендарный Свирепый Массивный Острый Опасный Большой Заострённый Громоздкий Лёгкий Тяжёлый Маленький Тупой Крошечный Позорный Несчастный Ужасный','Нереальный Смертельный Стойкий Скорострельный Спешный Устрашающий Прицельный Мощный Неистовый Вялый Неуклюжий Отвратительный','Мифический Мастерский Мистический Небесный Умелый Запретный Безумный Яростный Интенсивный Неумелый Помешанный Невежественный']
P=D['prefixes']
for i,t in enumerate(tables[:6]):
 rr=re.findall('<tr.*?</tr>',t,re.S)[1:]
 assert len(rr)==len(translations[i].split()),(i,len(rr))
 for j,r in enumerate(rr):
  a=clean(r).split()[:-2]
  if not i:
   if len(a)>2:effect={0:'защита',4:'крит',6:'урон',10:'движение',14:'скорость ближнего боя',18:'мана'}[j]
   en=a[-2];fx=effect+' '+a[-1]
  else:
   cols=['урон','скорость','крит','отбрасывание']
   if i==1:cols.remove('скорость')
   if i>=3:cols.insert(3,['размер','скорость снаряда','расход маны'][i-3])
   en=a[0];fx=', '.join(x+' '+y for x,y in zip(cols,a[1:]) if y!='-')
  P[str(i)+'-'+en]=[translations[i].split()[j],en,labels[i],fx,V]
P['3-Legendary2']=['Легендарный II','Legendary','Террариан','урон +17%, крит +8%, отбрасывание +17%',V]
for line in """Damaged Повреждённый −1 защиты
Unfinished Незаконченный −2 защиты
Torn Порванный −4 защиты · хардмод
Cracked Треснувший −6 защиты · хардмод
Trusty Надёжный +1 защиты
Fortified Укреплённый +2 защиты
Plated Пластинчатый +4 защиты
Reinforced Усиленный +6 защиты · от розовой редкости
Blessed Благословенный +8 защиты · от розовой редкости, после Плантеры
Phantasmal Призрачный +10 защиты · редкий, от розовой редкости, после Лунного лорда
Strong Крепкий +20 здоровья
Enchanted Зачарованный +40 маны
Lightweight Облегчённый −2 защиты, +6% движения
Frail Хрупкий −3 защиты, +6% крита и урона
Shiny Сияющий освещает окружение
Shamanic Шаманский +14% к длине кнута
Barbed Колючий наносит ответный урон
Elusive Неуловимый дольше неуязвимость после попадания
Shielded Защищённый иммунитет к отбрасыванию · хардмод
Rooted Укоренённый +4 защиты без движения
Speedy Стремительный +12,5% движения
Marine Морской позволяет плавать""".splitlines():
 en,ru,fx=line.split(' ',2)
 t='Шлем' if en=='Shiny' else 'Нагрудник' if en in 'Shamanic Barbed Elusive Shielded'.split() else 'Поножи' if en in 'Rooted Speedy Marine'.split() else 'Любая броня'
 P['split-'+en]=[ru,en,t,fx,S]
git='https://github.com/Fargo-Team/FargosSoulsMod/'
code=git+'blob/v2.0.0.14/'
D['sources']={'Steam · YaOchenHochyBigBog':'https://steamcommunity.com/sharedfiles/filedetails/?id=3793569180','Returnal · выпуск':git+'releases/tag/v2.0.0.14','Returnal · изменения 2.0':wiki(F,'2.0_(Souls)'),'Порядок Eternity Advisor':code+'Content/UI/EModeAdvisor/AdvisorEntries/AdvisorPriorityID.cs','Режим мира':code+'Core/ModeHandler.cs','Добыча Eternity':code+'Core/Globals/EModeNPCLoot.cs','Специальный слот':code+'Common/EModeAccessorySlot.cs','Предметы призыва':git+'tree/v2.0.0.14/Content/Items/Summons','Имена и условия Fargo’s':code+'Localization/ru-RU/Mods.FargowiltasSouls.NPCs.hjson','Описания предметов':code+'Localization/en-US/Mods.FargowiltasSouls.Items.hjson','Split · версия':wiki(S,'Main_Page'),'Split · маршрут':wiki(S,'Mod_progression'),'Split · боссы':wiki(S,'Bosses'),'Split · броня':wiki(S,'Armor_modifiers'),'Split · элементы':wiki(S,'Elements'),'Terraria · боссы':wiki(V,'Bosses'),'Terraria · события':wiki(V,'Events'),'Terraria · перековки':wiki(V,'Modifiers'),'Fargo’s Mutant · релиз':'https://github.com/Fargo-Team/FargosMutantMod/releases/tag/v3.4.0.6','Иконки Terraria · подборка':'https://github.com/Mowiewowie/Terraria-Tree/tree/HEAD/sprites'}
D['sources']['Fargo’s Mutant · релиз']=json.loads(read('modrelease'))['html_url']
versions={1:'1.0.7 · GitHub',2:'1.9.9 · описание',15:'2.0.0.14 · релиз GitHub',18:'3.4.0.6 · релиз GitHub',31:'1.0.11 · Wiki'}
D['sources']['SerousCommonLib']=json.loads(read('git0'))['html_url']
for i,n in enumerate([9,28,12,21,20]):
 versions[n]=re.search('version = ([.0-9]+)',read('build'+str(i)))[1]+' · код'
 D['sources'][mods[n][1]]='https://github.com/'+['JavidPack/BossChecklist','JavidPack/RecipeBrowser','JavidPack/Census','blushiemagic/MagicStorage','LucilleKarma/Luminance'][i]+'/blob/HEAD/build.txt'
for i,(k,name) in enumerate(mods):
 cat='Контент' if i in [15,18,31] else 'Баланс и мир' if i in [2,14,23,25] else 'Библиотеки' if i in [1,13,20,30] else 'Удобство и оформление'
 note=['Читаемость текста','Общая библиотека','Торговцы зельями и материалами. Проверяйте условия ассортимента','Смешивание текстур','Повторяет попытки перековки за монеты. Поддержка Вулкана не подтверждена','Освещение факелов','Полосы здоровья','Указатель направления на босса','Проверка совместимости','Журнал боссов. Восемь чемпионов убраны в Returnal','Кириллица','Заставки боссов','Условия заселения NPC','Зависимость Returnal','Настройки генерации мира и биомов','Основной маршрут и сложность','Освещение','Музыка, требуется Returnal','Торговцы призывами и событиями, повторные бои','Частота кадров','Библиотека эффектов','Сеть хранения и крафта. Меняет стартовый набор Returnal','Статистика боёв','Добыча жил ускоряет сбор ресурсов','Русификация','Удобства и автоматизация зависят от конфигурации. Не считаем расходники бесконечными','Связь хранилища и рецептов','Общая карта','Проверка действующих рецептов','Расширение магазинов','Библиотека интерфейса','Семь боссов, особая форма, ковка брони и перегрузка'][i]
 D['mods'].append([k,name,cat,versions.get(i,'Не подтверждена'),note])

D['stations'].update(amplifier='Усилитель Split',auto='Автомолот',advanced='Адамантитовая или титановая печь',water='У воды',honey='У мёда')
for k in 'beacon candle mirror artifact match'.split():I[k]['type']='Призыв'
for k,s in [('shot','beacon'),('paraffin','candle'),('mirage','mirror'),('coffin','artifact')]:B[k]['repeat']=s
B['shot']['fight']='После поклона босс телепортируется. Перемещайтесь между пятью метками пистолета до их взрыва и уходите от ледяной волны.'
B['shot']['spawn']+=' Группа NPC Миража в мире препятствует появлению.'
B['paraffin']['spawn']='Откройте тектоническую клетку во Владениях ключом от Breathtaker. Поговорите с освобождённой пленницей и бросьте вызов, оставаясь у ада.'
B['paraffin']['fight']='После звуковых волн уходите от удара руками. Две волны нот от гитары поднимаются из земли и падают обратно.'
B['wall']['fight']+=' В 2.0.0.15 ниже 60% здоровья цикл затрагивает сразу двух Голодных.'
B['menace']['spawn']+=' В 1.0.12 при повторе через астролога NPC возвращается сразу после боя.'
B['eye']['loot']+=', оберег алхимика I, открытие Алхимика и Зельевара при разрешённом заселении'
B['wall']['loot']+=', талисман удачи'
B['cult']['loot']+=', Пакт Мутанта'
B['trojan']['spawn']='Используйте гербовый щит в любое время. Найдите мастерскую белок и соберите доски. Для поимки белки понадобится сачок.'
B['trojan']['fight']='Поставьте высокие платформы, чтобы перепрыгивать через голову. Голова и корпус разрушаются отдельно. После потери головы отслеживайте значок корпуса.'
I['plank'].update(en='Workshop Planks',src='Мастерская белок. Также подойдёт разбор двух платформ или четырёх стен из этих досок.')
I['urn'].update(en='Cursed Urn',src='Ищите в подземной пустыне. Рецепт нужен только при нехватке природных урн.')
I['artifact']['src']='Алтарь. Используйте четыре самоцвета одной разрешённой группы. В расчёте выбран топаз.'
I['gizmo']['buy']='Twilight Walker в злом биоме ночью. Предмет не расходуется.'
I['lure']['buy']='Иногда продаёт странствующий торговец.'
I['olympic'].update(chance='100% за первую победу',gate='seth')
I['cup']['gate']='paraffin'
I['trusted']['gate']='plant'
I['erid']['gate']='cosmos'
I['energy']['gate']='abom'
I['Luminite']['gate']='moon'
I['Mechanical_Wheel_Piece']['src']='Близнецы, мешок сокровищ'
I['Mechanical_Wagon_Piece']['src']='Уничтожитель, мешок сокровищ'
I['Mechanical_Battery_Piece']['src']='Скелетрон Прайм, мешок сокровищ'
I['Arcane_Crystal']['fx']='На 5% меньше задержка восстановления маны'
I['Artisan_Loaf']['fx']='Доступ к станциям крафта на четыре блока дальше во всех направлениях'
I['Advanced_Combat_Techniques_Volume_Two']['url']=wiki(V,'Advanced Combat Techniques: Volume Two')
I['Deer_Thing']['drop']='Замороженные сундуки в пещерах'
I['Deer_Thing']['chance']='20% по текущей Wiki Terraria, для 1.4.4 не подтверждено'
for k in ['cup','trusted','tectonic','overload','dust','match','olympic','mirror','candle']:I[k]['url']=wiki(S,{'mirror':'Mirage','candle':'Paraffin','olympic':'Seth','trusted':'Insurgent'}.get(k,'Mod_progression'))
for k in ['urn','artifact']:I[k]['url']=code+'Content/Bosses/CursedCoffin/SummoningMethod/'+('CursedUrn' if k=='urn' else 'CursedArtifact')+'.cs'
for k in ['plank','ConcentratedRainbowMatter','OrdinaryCarrot']:I[k]['url']=D['sources']['Описания предметов']
for k in ['Life_Fruit','Aegis_Fruit']:I[k]['gate']='destroyer/twins/prime'
for k in ['Soul_of_Flight','Soul_of_Light','Soul_of_Night','Gelatin_Crystal','Truffle_Worm','Frost_Core','Forbidden_Fragment','Demon_Heart']:I[k]['gate']='wall'
for k in ['Ectoplasm','Prismatic_Lacewing']:I[k]['gate']='plant'
for k in ['beacon','mirror','candle']:I[k]['gate']={'beacon':'shot','mirror':'mirage','candle':'paraffin'}[k]
for k in ['Demonite','Crimtane']:rec('beacon','amplifier',k+'_Bar:3 Meteorite_Bar:3 dust:9')
rec('Meteorite_Bar','forge','Meteorite:3')
rec('artifact','altar','Clay_Block:15 Sturdy_Fossil:8 Topaz:4')
rec('Bottled_Water','water','Bottle')
rec('Bottled_Honey','honey','Bottle')
rec('Minecart_Upgrade_Kit','myth','Mechanical_Wheel_Piece Mechanical_Wagon_Piece Mechanical_Battery_Piece')
for k,p in [('Ambrosia','Apple'),('Galaxy_Pearl','Pink_Pearl'),('Gummy_Worm','Gold_Worm'),('Advanced_Combat_Techniques_Volume_Two','Spell_Tome')]:rec(k,'shimmer',p)
alc='https://github.com/VVV101/AlchemistNPCLite/blob/HEAD/'
for j,rate in enumerate([10,25,35,50],1):
 k='AlchemistCharmTier'+str(j)
 I[k]=dict(ru='Оберег алхимика '+str(j),en='Alchemist Charm Tier '+str(j),icon=art(k,'alc'+k+'.png'),type='В инвентаре',mod='AlchemistNPC Lite',src='Глаз Ктулху, первая победа' if j==1 else 'Улучшите предыдущий оберег',fx='Шанс сохранить зелье, скидка у трёх торговцев и продление эффектов на '+str(rate)+'%.'+(' Быстрые усиления из копилки.' if j>1 else ''),url=alc+'Items/Misc/'+k+'.cs',gate=['eye','worm/brain','wall','moon'][j-1])
for k,ru,en,src,fx,g in [('LuckCharm','Талисман удачи','Charm of Luck','Стена плоти','Повышает шанс удачных свойств оружия. Не влияет на аксессуары.','wall'),('LuckCharmT2','Талисман абсолютной удачи','Charm of Absolute Luck','Улучшение талисмана удачи','Даёт дополнительные попытки получить Угрожающий, Удачливый и Оберегающий на аксессуарах.','plant')]:
 I[k]=dict(ru=ru,en=en,src=src,fx=fx,mod='AlchemistNPC Lite',type='В инвентаре',icon=art(k,'alc'+k+'.png'),gate=g,url=alc+'Items/Misc/'+k+'.cs')
for a in ['Demonite_Bar','Crimtane_Bar']:
 for b in ['Shadow_Scale','Tissue_Sample']:rec('AlchemistCharmTier2','anvil','AlchemistCharmTier1 '+a+':15 '+b+':20')
for a in ['Adamantite_Bar','Titanium_Bar']:
 for b in ['Cursed_Flame','Ichor']:rec('AlchemistCharmTier3','myth','AlchemistCharmTier2 '+a+':15 '+b+':20')
rec('AlchemistCharmTier4','ancient','AlchemistCharmTier3 Luminite_Bar:10 Solar_Fragment:5 Nebula_Fragment:5 Stardust_Fragment:5 Vortex_Fragment:5')
rec('LuckCharmT2','myth','LuckCharm Shroomite_Bar:10 Soul_of_Fright:10 Soul_of_Sight:10 Soul_of_Might:10')
rec('Shroomite_Bar','auto','Chlorophyte_Bar Glowing_Mushroom:15')
for m,n in [('Adamantite',4),('Titanium',4),('Chlorophyte',5)]:rec(m+'_Bar','advanced',m+'_Ore:'+str(n))
for en,fx in [('Hard','+1,5% снижения урона'),('Armored','+3% снижения урона'),('Guarding','+1 защиты, в хардмоде +2'),('Warding','+2 защиты, в хардмоде +3, после Лунного лорда +4'),('Wild','+0,5% скорости атаки'),('Rash','+1% скорости атаки'),('Intrepid','+1,5% скорости атаки'),('Violent','+2% скорости атаки')]:
 p=P['0-'+en];p[3]=fx+' · базовая Terraria: '+p[3];p[4]=F
D['sources'].update({'Свойства аксессуаров':code+'Content/Items/EModeGlobalItem.cs','Fargo’s Mutant · автоперековка':'https://github.com/Fargo-Team/FargosMutantMod/blob/HEAD/Common/Systems/AutoReforge.cs','Обереги алхимика':alc+'Items/AlchemistGlobalItem.cs','Добыча оберегов':alc+'NPCs/ModGlobalNPC.cs','Состав групп рецептов':alc+'AlchemistNPCLiteWorld.cs','Торговцы и бонусы':alc+'Localization/en-US.hjson','Постоянные усиления':wiki(V,'Permanent_upgrades'),'Вулкан':wiki(S,'Vulcan'),'Повтор One-Shot':wiki(S,'Snow_Beacon')})

I['Artisan_Loaf']['src']='Скелет-торговец, 10 золотых в новолуние или соседние фазы серпа'
I['Advanced_Combat_Techniques_Volume_Two']['url']='https://terraria.wiki.gg/wiki/Advanced_Combat_Techniques:_Volume_Two'
D['sources']['Returnal · мастерская']='https://steamcommunity.com/sharedfiles/filedetails/changelog/2815540735'
D['sources']['Split · мастерская']='https://steamcommunity.com/sharedfiles/filedetails/changelog/3703340292'
D['sources']['Fargo’s · build.txt']=code+'build.txt'
D['sources']['Расходники и усиления Terraria']=wiki(V,'Consumables')
vs='0.1 1.0.7 1.9.9 1.2.6 2024.8.31 1.4.7 0.9.2.4 3.0.1 0.1.4.4 2.2.4 1.0.6 3.0 0.5.2.8 2.4.1 1.0.2.1 2.0.0.15 1.2.13 0.1.8 3.4.0.6'.split()
for j,v in enumerate(vs):D['mods'][j][3]=v+' · Steam'+(' (есть более новая запись без номера)' if j==11 else '')
D['mods'][31][3]='1.0.12 · Steam'
D['mods'][14][4]='Настройки генерации мира. В 1.0.2.1 убран множитель руд хардмода'
D['mods'][2][4]='Торговцы, обереги зелий и удачи. В коде HEAD уже 1.9.9.3, функции этой ветки требуют сверки с релизом.'
D['mods'][4][4]='Заменяет меню гоблина. В Fargo’s Mutant есть аналогичная опция AutoReforge. При конфликте интерфейсов оставьте одну.'
for i,m in enumerate(D['mods']):
 n='last'+m[0]
 if os.path.isfile(source_path(n)):
  s=page(n).split('Update:')
  if len(s)>1:
   print(i,s[1][:95])
   match=re.search(r'(?:Version |V | v)([0-9]+(?:.[0-9]+)+)',s[1][:130])
   if match:m[3]=match[1]+' · Steam'

for k in ['sigil','abomCurse','mutCurse','deviCurse','effigy','coat','lure']:
 I[k]['source']=git+'blob/v2.0.0.14/Content/Items/Summons/'+{'coat':'SquirrelCoatofArms','sigil':'SigilOfChampions','abomCurse':'AbomsCurse','mutCurse':'MutantsCurse','deviCurse':'DevisCurse','effigy':'CrystallineEffigy','lure':'MechLure'}[k]+'.cs'
for k in D['perks']:
 if I[k]['mod']==F:I[k]['source']=D['sources']['Добыча Eternity']

for k in B:
 if B[k]['mod']==S:assert B[k]['icon']
for k,v in I.items():assert v['icon'],k
for k in B:assert B[k]['icon'] and B[k]['hero']
assert len(set([r['id'] for group in D['recipes'].values() for r in group]))==sum(map(len,D['recipes'].values()))


for j,v in enumerate('0.6.6.5 1.0.14 0.7.0.11 0.4.10 0.8.9 3.2.1.164 1.8.3 1.0.0.15 0.1.5.2 0.12.0.3 1.8.1 0.3.0'.split(),19):D['mods'][j][3]=v+' · Steam'
D['mods'][21][3]+=' · код HEAD 0.7.1'
D['mods'][25][4]='Возврат свойств, переносные станции и бесконечные усиления. Число зелий для эффекта настраивается.'
q='https://github.com/487666123/ImproveGame/blob/1.4.4/'
D['sources'].update({'Quality of Terraria · настройки':q+'Common/Configs/ImproveConfigs.cs','Возврат перековки':q+'UI/PrefixRecallGUI.cs','Quality · возможности':q+'Localization/Config/en-US_Mods.ImproveGame.Configs.hjson','Журнал Quality 1.8.3':q+'Changelog/en/v1.8.x.md','Исключения слота пакта':code+'Common/Collections/SoulsItemSets.cs','Русские имена предметов':code+'Localization/ru-RU/Mods.FargowiltasSouls.Items.hjson','Призыв Саркофага':code+'Content/Bosses/CursedCoffin/SummoningMethod/CursedUrn.cs'})
B['unchained']['hero']=B['unchained']['icon']=art('ultimate','seth2') or B['seth']['icon']
B['trojan']['spawn']=B['trojan']['spawn'].replace('мастерскую белок','мастерскую белок на противоположной от Данжа стороне мира')
B['twins']['fight']='В Returnal у глаз общее здоровье. Следите за линиями двойного лазера Ретинайзера. При снижении здоровья Спазматизм чаще выпускает электрические шары.'
B['brain']['fight']='Бой принудительно включает Багрянец. Ищите промежутки во вращающемся строю прислужников. Во второй фазе после дезориентации берегитесь стены иллюзий.'
B['skeletron']['fight']='У рук общая полоса здоровья. Сначала уничтожьте их, затем сражайтесь с головой. В финале руки возвращаются неуязвимыми. Закончите до рассвета.'
B['queen']['fight']='Удары о землю чередуют веер геля и призыв слизней, создающих вертикальные шипы. Не теряйте босса из вида дольше пяти секунд.'
B['moon']['fight']='Смотрите на цвет щупалец. Космический резонанс умножает урон соответствующего фазе класса на 1,75. Вне фазы призыва урон призывного оружия ×0,5. Сохраните высоту для обхода луча, затем атакуйте сердце.'
for k,s in {'trojan':'Голова больше не наносит контактный урон, при разбеге виден дым.','eye':'В первой фазе рывки ускоряются в серии. Переход на 60% здоровья.','worm':'В первые две секунды после появления червь не наносит контактный урон и не стреляет.','coffin':'Во время пескопада нет контактного урона.','baron':'Ядерный снаряд проходит сквозь блоки, пока не выйдет на прямую видимость.','destroyer':'Зонды появляются в рамках атак. Уничтоженные зонды падают и взрываются.','prime':'Конечности невосприимчивы к дебаффам. После вращения возможен выпад.','light':'Каждая атака накладывает Smite на 4 секунды. Последняя фаза отчаяния убрана.','plant':'Во время боя активен биом джунглей, во второй фазе снижение урона составляет 20%.','golem':'Кулаки невосприимчивы к дебаффам. Лечение тела осталось только на For the worthy.','duke':'Вторая фаза начинается на 70% здоровья без полного исцеления.','empress':'Днём босс также отключает эффекты уклонения.','cosmos':'Поблизости от чёрных дыр доступен бесконечный полёт.'}.items():B[k]['fight']+=' '+s
I['MutantsPact']['fx']+=' Среди исключений — шесть типов душ хардмода и их версии в бутылках.'
D['mini']={}
for row in """0|Matthew|Мэтью|Разбудите Девиантт, ищите на поверхности. После боя заберите подарок у неё.|Matthew
1|Colossus|Колосс|Кровавая луна. Уходите от линии выстрела и трёх волн молота. За первую победу дают нефрит, агат и турмалин.|pic16
1|Tyrantlion|Муравьиный тиран|Песчаная буря или переносная колония муравьёв. Добыча — Пески времени и одно из двух оружий.|Tyrantlion
1|Escarghost|Улитка-призрак|Метель или скользкая ветка. Даёт замёрзшие лёгкие и одно из двух оружий.|Escarghost
2|Dragon Snatcher|Дракон-хвататель|Логово в подземных джунглях или семя дракона. Награда — нефритовый дракон или взрывной бутон.|DragonSnatcher
2|Goblin Warlock|Гоблин-призыватель|Армия гоблинов в хардмоде. В Eternity шанс добыть проклятый мешочек — 25%.|extraGoblin_Warlock
2|Dark Mage|Тёмный маг|Армия Древних. Защищайте кристалл от призванных скелетов. Возможная награда — военный стол.|extraDark_Mage
4|Breathtaker|Похититель дыхания|Бросьте спичку в лаву ада, уходите из конуса атаки. Даёт ключ и 7–15 тектонических пластин.|extraBreathtaker
4|Fairyfly|Фея-мотылёк|Дождь в Святыне. Источник светового ядра.|pic19
4|Commando|Коммандос|Раскройте подмену горожанина струёй воды или слизи. После победы и марсиан подготовьте жильё.|pic17
4|Dreadnautilus|Дреднаутилус|Рыбалка в Кровавую луну. Источник кровавого посоха.|aDreadnautilus
4|Flying Dutchman|Летучий голландец|Вторжение пиратов. Разрушьте пушки. В Eternity есть отдельный бросок на редкую пиратскую добычу.|aFlying_Dutchman
5|Ogre|Огр|Второй уровень Армии Древних. Медали и аксессуары турелей.|aOgre
7|Mourning Wood|Траурное древо|Тыквенная луна. Держитесь над землёй и собирайте жуткую древесину.|aMourning_Wood
7|Pumpking|Тыквенный король|Тыквенная луна. В Eternity шанс выпадения плаща — 20%.|aPumpking
7|Everscream|Вечнозелёная ель|Морозная луна. Источник рождественского оружия.|aEverscream
7|Santa-NK1|Санта-НК1|Морозная луна. Уходите от ракет и очередей. Источник цепной пушки.|aSanta-NK1
7|Ice Queen|Ледяная королева|Морозная луна. В Eternity шанс выпадения тиары — 20%.|aIce_Queen
8|Martian Saucer|Марсианская тарелка|Марсианское безумие. Уходите вбок от луча. Шанс пульта Eternity — 20%.|aMartian_Saucer""".splitlines():
 st,en,ru,desc,a=row.split('|');m=F if a in ['Matthew','Tyrantlion','DragonSnatcher','Escarghost'] else S if en in ['Colossus','Breathtaker','Fairyfly','Commando'] else V
 id=en.replace(' ','_');icon=art('mini'+id,a+'_Head_Boss.png' if m==F else a)
 D['mini'][id]=dict(stage='s'+st,mod=m,ru=(loc(a,'NPCs') if m==F else '') or ru,en=en,desc=desc,icon=icon,url=wiki(m,en))
for n in ['Matthew','Tyrantlion','DragonSnatcher','Escarghost']:D['sources'][n]=code+'Content/Bosses/'+n+'/'+n+'.cs'

I['erid']['en']='Starstep Crystal'
I['erid']['url']=wiki(F,'Starstep Crystal')
B['cosmos']['loot']='Звездоступенчатый кристалл, Сила космоса'
B['mutant']['spawn']='Используйте проклятие Мутанта. Кукла вуду Отвратта удалена в Returnal 2.0.'
D['stages']['s10']['notes'][1]='Космос • Оставьте люминит для печати и последующих проклятий. Звездоступенчатые кристаллы нужны для призыва Мутанта.'
I['sigil']['src']='Древний манипулятор. Не расходуется. Правой кнопкой в руке проверьте, кто будет призван в текущем биоме.'
for r in D['recipes']['Orichalcum_Bar']:r['parts']['Orichalcum_Ore']=4
for r in D['recipes']['Adamantite_Bar']:r['parts']['Adamantite_Ore']=4
for r in D['recipes']['Titanium_Bar']:r['parts']['Titanium_Ore']=4
ai=json.loads(read('ai.json'))+['Content/Bosses/VanillaEternity/QueenSlime/QueenSlime.cs']
for line in """trojan TrojanSquirrel На земле быстрее подстраивает шаг под смену направления. Оставляйте место для разворота ещё до разрушения деталей.
king KingSlime Предупреждение перед взрывом сокращено с 70 до 35 тактов. Выходите из зоны сразу.
eye EyeOfCthulhu В первой серии четыре рывка вместо трёх. Не разворачивайтесь после третьего.
coffin CursedCoffin Контакт дополнительно накладывает проклятие на секунду и мешает применению предметов.
worm EaterOfWorlds Бюджет одного из залпов увеличен с 12 до 16 снарядов и делится между головами.
brain BrainOfCthulhu Базовое время телепорта сокращено с 50 до 30 тактов.
bee QueenBee Короче предупреждение перед рывком и пауза в конце серии.
deer Deerclops Окно атаки рук сокращено со 115 до 105 тактов.
skeletron Skeletron В дополнительном залпе с четырёх диагоналей летят группы по пять снарядов.
devi DeviBoss Во время атаки сердцами они появляются чаще. Не идите долго в одном направлении.
wall WallOfFlesh Переходы во вторую и третью фазы происходят ниже 90% и 80% здоровья. Финальная начинается уже ниже четверти.
queen QueenSlime Подготовка вертикального удара сверху занимает 18 тактов вместо 25.
baron BanishedBaron После погони пауза сокращена с 80 до 30 тактов.
destroyer Destroyer Вторая фаза начинается сразу после снижения здоровья ниже 95%, в Eternity порог составляет 75%.
twins Twins При подготовке рывка Ретинайзера базовое время сокращено со 105 до 95 тактов.
prime SkeletronPrime Ещё четыре конечности начинают появляться уже ниже 80% здоровья, вне вращения.
light Lifelight Вторая фаза начинается на 75% здоровья вместо примерно двух третей.
plant Plantera В радиальной атаке четыре направления вместо трёх. Проверяйте и боковые проходы.
golem Golem После установки гейзеров счётчик ударов продвигается быстрее. В For the worthy дополнительно действует лечение тела.
betsy Betsy Базовое оглушение вдвое короче. Во второй фазе на атаку остаётся лишь малая часть этого окна.
duke DukeFishron Третья фаза активируется уже ниже 27% здоровья. Заранее отведите торнадо.
empress EmpressOfLight Лимит стен из мечей увеличен с трёх до четырёх.
cult LunaticCultist Базовая смена позиции занимает 22 такта вместо 30. Следите за новой точкой до окончания залпа.
moon MoonLord Появляется дополнительная атака из четырёх колец сфер.
timber TimberChampion Базовый порог ожидания прыжка снижен с 60 до 30 тактов.
terra TerraChampion Для одной из атак змей получает скорость 32 вместо 22. Избегайте тесных тоннелей.
earth EarthChampion Веер состоит из пяти огненных шаров вместо трёх.
nature NatureChampion Пауза между командами голов сокращена с 330 до 250 тактов.
life LifeChampion Базовое ожидание сокращено со 120 до 70 тактов.
death ShadowChampion На подготовку одной из атак отведено 30 тактов вместо 90.
soul SpiritChampion В залпе 12 костяных крестов вместо трёх.
will WillChampion Огненные шары имеют предупреждение в 25 тактов вместо 45.
cosmos CosmosChampion Время атаки кулаком сокращено с 80 до 45 тактов.
abom AbomBoss Лазерный веер сопровождается увеличенным числом ракет во всех фазах.
mutant MutantBoss В серии прямых выпадов копьём увеличено минимальное число атак. Не тратьте весь запас полёта на первые выпады.""".splitlines():
 k,f,t=line.split(' ',2)
 B[k]['maso']=t
 B[k]['source']=code+next(x for x in ai if os.path.basename(x) in [f+'.cs',f+'Rework.cs'])
B['abom']['fight']=B['abom']['fight'].split(' В Masochist')[0]
B['mutant']['fight']=B['mutant']['fight'].split(' В Masochist')[0]
for k in ['cosmos','earth','terra','life','timber','nature','death','soul','will']:B[k]['spawn']+=' Используйте печать. Правой кнопкой заранее проверьте выбранного чемпиона.'

mm='https://github.com/Fargo-Team/FargosMutantMod/blob/HEAD/'
for k in ['parts','omniForge']:I[k]['mod']="Fargo’s Mutant"
for k in ['Mythril_Anvil','Orichalcum_Anvil','Hellforge','Adamantite_Forge','Titanium_Forge','Autohammer','Ancient_Manipulator','omniForge']:I[k]['type']='Станция крафта'
I['Ancient_Manipulator']['gate']='cult'
I['Autohammer']['gate']='plant'
I['omniForge']['gate']='moon'
I['omniForge']['source']=mm+'Content/Items/Tiles/LuminiteOmniforge.cs'
I['parts']['source']=mm+'Content/Items/Misc/GizmoParts.cs'
for m in ['Iron','Lead']:rec('Chain','anvil',m+'_Bar',15)
rec('parts','anvil','Wood:10 Chain:30 Glass:4')
for m,n in [('Mythril',10),('Orichalcum',12)]:rec(m+'_Anvil','anvil',m+'_Bar:'+str(n))
for m in ['Adamantite','Titanium']:
 rec(m+'_Forge','myth',m+'_Ore:30 Hellforge')
 for an in ['Mythril','Orichalcum']:rec('omniForge','hand','parts:5 Luminite_Bar:25 '+m+'_Forge '+an+'_Anvil Crystal_Ball Autohammer Ancient_Manipulator')
D['sources'].update({'Fargo’s Mutant · пороги':mm+'Common/Configs/FargoServerConfig.cs','Fargo’s Mutant · эффекты':mm+'Localization/en-US/Mods.Fargowiltas.Configs.hjson','Кузница':I['omniForge']['source'],'Детали механизмов':I['parts']['source']})
for b in B.values():
 for f in ['spawn','fight','loot']:
  b[f]=b[f].replace('Пакт Мутанта','Договор Мутанта').replace('Девианта','Девиантт').replace('Искажённая энергия','Энергия Девиантт').replace('Энергия мерзости','Отвратительная энергия').replace('Печать чемпионов','Символ чемпионов').replace('печать чемпионов','символ чемпионов').replace('печати чемпионов','символа чемпионов')
  if b.get('summon')=='sigil':b[f]=b[f].replace('печать','символ')
for k in ['trojan','spirit','shot','worm','brain','bee','menace','deer','coffin','devi','queen','paraffin','baron','mirage','light','insurgent','betsy','duke','empress','seth','unchained','timber','terra','earth','nature','life','death','soul','will']:B[k]['branch']=True
for k,b in B.items():
 if k in ['worm','brain']:b['branch']='Альтернатива'
 elif k in ['timber','terra','earth','nature','life','death','soul','will']:b['branch']='Мини-босс'
 elif b.get('branch'):b['branch']='Побочная ветка'
for n in D['stages'].values():n['notes']=[x.replace('Печать выбирает','Символ выбирает').replace('для печати и последующих','для символа и последующих') for x in n['notes']]
for k in ['trojan','coffin','devi','baron','light','cosmos','abom','mutant']:
 b=B[k]
 if not b.get('source'):b['source']=D['sources']['Returnal · изменения 2.0']

