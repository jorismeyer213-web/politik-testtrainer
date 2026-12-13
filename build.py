# Baut index.html für den Politik-Trainer (HTML + CSS; nur ein kleines Skript verhindert das Einfügen).
# Aufruf: python3 build.py
import html, pathlib, re

HERE = pathlib.Path(__file__).parent
OUT = HERE / "testtrainer-umwelt-nachhaltigkeit.html"
e = html.escape

# ================================================================ Inhalte
PASSWORT = "Waldregel17"   # Passwort zum Auswerten (Groß-/Kleinschreibung egal)
LEHRER = "Tafelbild241"    # Passwort für die Lösungsansicht: alles gelöst und ausgefüllt

# Eine Aufgabe besteht aus "blocks". Bausteine:
#  ("note", html)                         Info-Kasten (eigener Text, HTML erlaubt)
#  ("step", nr, titel, hinweis)           Zwischenüberschrift für Schritt-für-Schritt
#  ("mc", frage, [antworten], richtig, erklärung)
#  ("rows", unterzeile|None, [auswahl], [(text, richtig, erklärung), ...])
#  ("gap", dict(text|lines, style, bank, explain))   Lücken: {Lösung|Variante|...}
#  ("short", [(frage, platzhalter, musterantwort), ...])
#  ("sdg",)                               Die 17 Ziele als Kachel-Raster

TEIL1 = "Teil 1 · Wir (ver-)brauchen die Umwelt"
TEIL2 = "Teil 2 · Nachhaltig handeln"

LEARN1 = dict(kind="learn", id="l1", teil=TEIL1, seite="S. 238/239", min=3,
 title="Das musst du wissen: Umwelt und Klima",
 points=[
  "Der Mensch belastet die Natur stark und verbraucht immer mehr <b>Ressourcen</b>. Gewässer, Böden und Wälder werden verschmutzt. Autos, Kraftwerke und Heizungen bringen <b>Schadstoffe</b> in die Luft.",
  "Die Schadstoffe bleiben nicht da, wo sie entstehen. Sie sammeln sich in der <b>Atmosphäre</b>, der Lufthülle der Erde, und halten dort Wärme fest wie das Glas in einem Gewächshaus. Das ist der <b>Treibhauseffekt</b>. Besonders wichtig ist <b>Kohlendioxid (CO₂)</b>: Es ist nur 0,04 Prozent der Luft, beschleunigt aber den <b>Klimawandel</b>.",
  "Bis in die 1970er-Jahre gab es kaum Umweltschutz. <b>1972</b> erschien der Bericht des <b>Club of Rome</b>: „Die Grenzen des Wachstums“. Die Erde kann nicht immer mehr Menschen mit Rohstoffen, Wasser und Nahrung versorgen. Langsam begann ein Umdenken.",
  "Der Klimawandel ist eine der größten Herausforderungen. Der <b>Meeresspiegel</b> steigt, Küsten und Wohngebiete werden überschwemmt, auf der Südhalbkugel wird Wasser knapper. Forscher rechnen bis 2100 mit etwa 3 bis über 6 Grad mehr. Einig sind sich alle: Die Erwärmung muss <b>begrenzt</b> werden.",
  "<b>Umweltpolitik</b> geht nur gemeinsam. Sie muss alle <b>Akteure</b> ansprechen (Verbraucher, Wirtschaft, Staat), in alle <b>Bereiche</b> wirken (Energie, Industrie, Bau, Landwirtschaft, Verkehr, Tourismus), alle <b>Ebenen</b> erreichen (lokal bis international) und alle <b>Mittel</b> nutzen.",
  "Die <b>Mittel</b> der Umweltpolitik sind: Informationen, Verbote und Vorgaben, Steuern und Gebühren, freiwillige Selbstverpflichtungen und Förderungen.",
 ],
 words=[("Atmosphäre", "Lufthülle der Erde, vor allem aus Stickstoff und Sauerstoff."),
        ("Klima", "Durchschnitt des Wetters an einem Ort über lange Zeit."),
        ("Treibhauseffekt", "Gase wie CO₂ halten in der Atmosphäre Wärme fest. Dadurch wird die Erde wärmer."),
        ("Ressourcen", "Rohstoffe und Vorräte der Natur, z. B. Holz, Kohle, Wasser.")],
 merke="Umweltschutz heißt: alle, überall, auf allen Ebenen, mit allen Mitteln.")

LEARN2 = dict(kind="learn", id="l2", teil=TEIL2, seite="S. 240/241", min=3,
 title="Das musst du wissen: Nachhaltigkeit",
 points=[
  "Das Wort <b>Nachhaltigkeit</b> kommt aus der <b>Forstwirtschaft</b>. Seit dem 18. Jahrhundert pflanzt man für gefällte Bäume sofort neue. So gibt es auch in Zukunft genug Holz.",
  "Heute heißt nachhaltig: Wir wollen gut leben, aber nicht auf Kosten <b>zukünftiger Generationen</b>. Das gilt für Landwirtschaft, Industrie, Handwerk und für jeden Einzelnen.",
  "Das <b>Dreieck der Nachhaltigkeit</b> hat drei gleich wichtige Ecken: <b>Ökologie</b> (Umwelt schützen), <b>Wirtschaft</b> (sparsam mit knappen Gütern umgehen) und <b>Soziales</b> (gutes Leben für alle Menschen). Bei jeder Entscheidung zählen alle drei.",
  "Warum jetzt? 200 Jahre lang gingen die Menschen sorglos mit Rohstoffen um. Kohle, Erdöl und Erdgas galten als unendlich. Heute leben mehr Menschen auf der Erde, die Wirtschaft wächst, der Energiebedarf steigt. Die Rohstoffe werden knapp.",
  "<b>Agenda 21</b> (1992): Fast alle Staaten verpflichten sich, nachhaltig zu wirtschaften. Umgesetzt wird das vor allem vor Ort, in Städten und Gemeinden. Motto: <b>Global denken, lokal handeln.</b>",
  "<b>Agenda 2030</b> (2015): Die Vereinten Nationen (UN) beschließen <b>17 Ziele</b> für nachhaltige Entwicklung. Dazu gehört <b>BNE</b>, Bildung für nachhaltige Entwicklung. Niedersachsen hat dafür BNE-Schulen. Die Ziele hängen zusammen: Saubere Energie hilft zum Beispiel auch dem Klimaschutz.",
 ],
 words=[("ökologisch", "die Umwelt schützend."),
        ("ökonomisch", "wirtschaftlich, sparsam mit knappen Gütern."),
        ("Agenda", "lateinisch: „das, was getan werden muss“."),
        ("Globalisierung", "weltweite Verflechtung von Wirtschaft, Politik und Kommunikation."),
        ("vernetztes Denken", "nicht nur auf eine Sache schauen, sondern darauf, wie Umwelt, Wirtschaft und Soziales zusammenhängen.")],
 merke="Nachhaltig handeln heißt: nur so viel verbrauchen, dass auch in Zukunft noch genug da ist.")

SECTIONS = [
 LEARN1,

 dict(teil=TEIL1, seite="S. 238", min=4, title="Wie wir die Umwelt belasten",
  task="Füll die Lücken aus. Groß- und Kleinschreibung ist egal.",
  blocks=[
   ("gap", dict(text=
     "Der Mensch verbraucht immer mehr "
     "{Rohstoffe|Ressourcen}. Autos, {Kraftwerke} und Heizungen belasten die Luft mit {Schadstoffen|Schadstoffe|Abgasen}. "
     "Diese sammeln sich in der {Atmosphäre|Atmosphaere}, der Lufthülle der Erde. Besonders wichtig ist das Gas "
     "{CO₂|CO2|Kohlendioxid|Kohlenstoffdioxid}. Es macht nur {0,04|0.04} Prozent der Luft aus, beschleunigt aber den "
     "{Klimawandel}. Bis in die {1970er|70er}-Jahre gab es kaum Umweltschutz. Im Jahr {1972} veröffentlichte der "
     "{Club of Rome} den Bericht „Die {Grenzen} des Wachstums“.",
     explain="Merke dir vor allem die Kette: Schadstoffe → Atmosphäre → Klimawandel.")),
  ]),

 dict(teil=TEIL1, seite="S. 238", min=3, title="Stimmt das?",
  task="Entscheide. Am Ende siehst du, ob es stimmt und warum.",
  blocks=[
   ("rows", None, ["Richtig", "Falsch"], [
    ("Klima ist das Wetter von heute und morgen.", 1,
     "Klima ist der Durchschnitt des Wetters über einen langen Zeitraum, nicht das Wetter von einem Tag."),
    ("Die Atmosphäre besteht vor allem aus Stickstoff und Sauerstoff.", 0,
     "Genau. CO₂ ist nur ein ganz kleiner Teil (0,04 %), aber ein sehr wichtiger."),
    ("Die Schadstoffe bleiben in den Städten, in denen sie entstehen.", 1,
     "Sie sammeln sich in der Atmosphäre. Deshalb ist Luftverschmutzung ein weltweites Problem."),
    ("Umweltschutz war von Anfang an die Forderung von sehr vielen Menschen.", 1,
     "Am Anfang forderten das nur Wenige. Erst nach und nach wurde es ein wichtiges Thema in Politik und Gesellschaft."),
    ("Während die Umweltprobleme größer wurden, wuchs die Wirtschaft weltweit weiter.", 0,
     "Richtig. Genau das ist das Problem: mehr Wachstum heißt meistens mehr Verbrauch."),
    ("Alle Klimaforscher sagen genau voraus, dass es bis 2100 sechs Grad wärmer wird.", 1,
     "Manche rechnen mit über 6 Grad, andere mit etwa 3 Grad. Einig sind sie sich nur darin, dass die Erwärmung begrenzt werden muss."),
   ]),
  ]),

 dict(teil=TEIL1, seite="M1, S. 238", min=6, title="Eine Karikatur knacken",
  task="Karikaturen kommen oft in Arbeiten dran. Hier übst du die drei Schritte.",
  blocks=[
   ("note", "<b>Die Karikatur M1</b> (Jupp Wolter, 1978) heißt „So leben wir alle Tage …“. Schau sie dir im Buch auf S. 238 an. "
            "Kurz gesagt: Drei Männer stehen auf einem Floß aus Baumstämmen mitten im Wasser. Auf dem Floß steht „Energievorrat“. "
            "Einer hackt Holz, einer sägt am Floß, einer trägt Holz zum Feuer. Alle lachen."),
   ("step", 1, "Beschreiben", "Was ist zu sehen? Noch ohne Deutung."),
   ("mc", "Was machen die Männer?",
    ["Sie bauen das Floß größer, damit mehr Leute Platz haben.",
     "Sie zersägen ihr eigenes Floß und verbrennen das Holz.",
     "Sie angeln Fische, weil sie Hunger haben."], 1,
    "Sie verheizen genau das, was sie über Wasser hält."),
   ("step", 2, "Deuten", "Wofür stehen die Dinge im Bild?"),
   ("gap", dict(text=
     "Das Floß steht für die {Erde|Welt|Natur}. Das Holz steht für die {Rohstoffe|Ressourcen|Energie|Energievorräte}, "
     "die wir verbrauchen. Die Männer lachen. Das zeigt: Sie merken die {Gefahr|Folgen|Probleme} nicht.",
     explain="Die Aussage: Die Menschen zerstören ihre eigene Lebensgrundlage und finden das auch noch lustig.")),
   ("step", 3, "Beurteilen", "Hat der Zeichner recht? Deine Meinung mit Grund."),
   ("short", [("Die Karikatur ist von 1978. Ist sie heute noch aktuell? Schreib 1 bis 2 Sätze mit einem Beispiel.",
               "Ich finde, die Karikatur ist …, weil …",
               "Ja, die Karikatur ist immer noch aktuell. Wir verbrennen weiter Kohle, Öl und Gas, obwohl wir wissen, dass das den Klimawandel beschleunigt. Wir „sägen“ also immer noch an unserem eigenen Floß.")]),
  ]),

 dict(teil=TEIL1, seite="T1 + T3, S. 238", min=4, title="Ursache und Folge: der Klimawandel",
  task="Ergänze die Kette von oben nach unten. So siehst du, wie eins zum anderen führt.",
  blocks=[
   ("gap", dict(style="chain", lines=[
     "Fabriken, {Autos|Verkehr|Kraftwerke} und Heizungen stoßen Abgase aus.",
     "Gase wie CO₂ sammeln sich in der {Atmosphäre|Atmosphaere} und halten Wärme fest. Das ist der {Treibhauseffekt|Treibhaus-Effekt}.",
     "Die Erde wird {wärmer|heißer|waermer}. Das nennt man Erderwärmung.",
     "Folge 1: Der {Meeresspiegel} steigt. Küsten und Wohngebiete werden {überschwemmt|überflutet|ueberschwemmt}.",
     "Folge 2: Auf der {Südhalbkugel|Suedhalbkugel} wird Wasser noch knapper.",
   ], bank=True)),
   ("gap", dict(text=
     "Manche Forscher rechnen bis zum Jahr 2100 mit über {6|sechs} Grad mehr, andere mit etwa {3|drei} Grad. "
     "Einig sind sich alle: Die Erderwärmung muss {begrenzt|gebremst|gestoppt} werden.", bank=False,
     explain="Die Zahlen sind unterschiedlich, aber die Forderung ist bei allen gleich.")),
  ]),

 dict(teil=TEIL1, seite="T4 + M4, S. 238/239", min=5, title="Wie macht man Umweltpolitik?",
  task="Ergänze zuerst die vier „alle“. Ordne danach jede Aussage einem Mittel zu.",
  blocks=[
   ("gap", dict(text=
     "Wer die Umwelt wirksam schützen will, muss alle {Akteure} ansprechen (Verbraucher, Wirtschaft, Staat), "
     "in alle {Bereiche} hineinwirken (zum Beispiel Verkehr oder Landwirtschaft), alle {Ebenen} ansteuern "
     "(von lokal bis {international|weltweit}) und alle {Mittel} nutzen.",
     explain="Kurz gesagt: alle, überall, auf allen Ebenen, mit allen Mitteln.")),
   ("rows", "Welches Mittel steckt in der Aussage?",
    ["Information", "Verbot / Vorgabe", "Steuer / Gebühr", "Förderung", "Freiwillig"], [
    ("„Wer mit dem Auto in die Innenstadt fährt, soll dafür bezahlen.“", 2,
     "Eine Gebühr macht Autofahren teurer. Dann steigen mehr Menschen aufs Rad um."),
    ("„Der Staat gibt Geld dazu, wenn jemand ein E-Auto kauft.“", 3,
     "Das ist eine Förderung, auch Prämie genannt. Niemand wird gezwungen."),
    ("„Verbraucher sollen erfahren, wie klimaschädlich die Herstellung von Fleisch ist.“", 0,
     "Information: Wer mehr weiß, entscheidet vielleicht anders."),
    ("„Die Landwirtschaft bekommt feste Vorgaben, wie viele Klimagase sie einsparen muss.“", 1,
     "Eine Vorgabe ist Pflicht. Die Landwirtschaft verursacht fast so viele Klimagase wie der Straßenverkehr."),
    ("„Alles, was dem Klima schadet, wird durch eine CO₂-Steuer teurer.“", 2,
     "Mit dem Geld kann der Staat zum Beispiel Radwege bauen oder arme Menschen entlasten."),
    ("„Eine Firma verspricht von sich aus, keine Plastiktüten mehr anzubieten.“", 4,
     "Das ist eine freiwillige Selbstverpflichtung. Kein Gesetz zwingt die Firma."),
   ]),
  ]),

 dict(kind="write", teil=TEIL1, seite="M4, S. 239", min=8,
  title="Verbieten oder fördern?", op="Beurteile",
  task="welche Mittel der Umweltpolitik am besten helfen, den Klimawandel zu bremsen. Geh auf mindestens drei Mittel aus M4 ein.",
  opinfo="<b>Beurteilen heißt:</b> Du sagst deine eigene Meinung und begründest sie mit Fakten. Nenne Gründe dafür und dagegen und schreib am Ende ein Fazit.",
  minlength=200, placeholder="Ich finde, man sollte …",
  tips=["Ich finde, man sollte …", "… finde ich gut, weil …", "… finde ich auch sinnvoll, weil …",
        "… finde ich schwierig, weil …", "Nur … reicht meiner Meinung nach nicht, weil …", "Insgesamt …"],
  solution=["Ich finde, man sollte mehrere Mittel zusammen nutzen.",
            "Eine CO₂-Steuer finde ich gut, weil dann klimaschädliche Sachen teurer werden. Mit dem Geld kann der Staat Radwege bauen oder arme Menschen entlasten.",
            "Förderungen für E-Autos finde ich auch sinnvoll, weil man so niemandem etwas verbietet und trotzdem mehr klimafreundliche Autos gekauft werden.",
            "Gebühren für Autos in der Innenstadt finde ich schwierig, weil das vor allem Leute trifft, die auf ihr Auto angewiesen sind. Nur Infos für Verbraucher reichen meiner Meinung nach nicht, weil viele trotzdem nichts ändern.",
            "Insgesamt hilft eine Mischung am meisten: Klimaschädliches wird teurer, Klimafreundliches wird gefördert."],
  also="<b>Auch richtig:</b> Du kannst dich auch klar für eine Seite entscheiden. Wichtig ist, dass du Gründe dafür und dagegen nennst.",
  checks=["Am Anfang steht deine Meinung.",
          "Du gehst auf mindestens drei Mittel aus M4 ein (z. B. CO₂-Steuer, Förderung, Gebühr, Information, Vorgaben).",
          "Bei jedem Mittel sagst du, warum du es gut oder schwierig findest.",
          "Du nennst auch Nachteile.",
          "Am Ende steht ein Fazit, das zu deiner Meinung vom Anfang passt."]),

 LEARN2,

 dict(teil=TEIL2, seite="T1, S. 240", min=3, title="Die Geschichte vom Wald",
  task="Woher kommt das Wort „Nachhaltigkeit“? Füll die Lücken aus.",
  blocks=[
   ("gap", dict(text=
     "Der Begriff „Nachhaltigkeit“ stammt aus der {Forstwirtschaft}. Seit dem {18.|18|achtzehnten} Jahrhundert werden "
     "für gefällte {Bäume|Baeume} sofort neue angepflanzt. So gibt es auch in der {Zukunft} genug Holz. "
     "Heute bedeutet nachhaltig: Wir leben gut, aber nicht auf Kosten {zukünftiger|künftiger|kommender|späterer|zukuenftiger} Generationen.",
     explain="Die Idee vom Wald gilt heute für alles: Nimm nur so viel, wie nachwachsen kann.")),
  ]),

 dict(teil=TEIL2, seite="M1, S. 240", min=3, title="Das Dreieck der Nachhaltigkeit",
  task="Zu welcher Ecke des Dreiecks passt das Beispiel am besten?",
  blocks=[
   ("rows", None, ["Ökologie", "Wirtschaft", "Soziales"], [
    ("Ein Bach wird sauber gehalten, damit Fische darin leben können.", 0, "Hier geht es um den Schutz der Natur, also Ökologie."),
    ("Ein Betrieb geht sparsam mit knappen Rohstoffen um und macht trotzdem Gewinn.", 1, "Sparsam mit knappen Gütern umgehen heißt ökonomisch handeln."),
    ("Alle Kinder bekommen eine gute Schulbildung, egal wie viel Geld ihre Eltern haben.", 2, "Es geht um faire Chancen für alle Menschen, also Soziales."),
    ("Arbeiter bekommen faire Löhne und sichere Arbeitsplätze.", 2, "Gute Arbeitsbedingungen gehören zur sozialen Ecke."),
    ("Auf einer Wiese entsteht ein Schutzgebiet für Bienen und Vögel.", 0, "Tiere und Pflanzen schützen ist Ökologie."),
    ("Eine Stadt sorgt dafür, dass Firmen und Jobs vor Ort bleiben.", 1, "Firmen und Arbeitsplätze halten ist die wirtschaftliche Ecke."),
   ]),
   ("mc", "Was ist beim Dreieck der Nachhaltigkeit das Wichtigste?",
    ["Die Umwelt ist immer wichtiger als alles andere.",
     "Alle drei Ecken sind gleich wichtig und werden bei jeder Entscheidung beachtet.",
     "Zuerst kommt die Wirtschaft, um den Rest kümmert man sich später."], 1,
    "Die drei Bereiche sind gleichberechtigt. Nachhaltig ist nur, was alle drei berücksichtigt."),
  ]),

 dict(teil=TEIL2, seite="M1, S. 240", min=5, title="Fallbeispiel: Wiese oder Gewerbegebiet?",
  task="Wende das Dreieck auf einen echten Fall an. Es gibt nicht nur eine richtige Antwort.",
  blocks=[
   ("note", "<b>Der Fall:</b> Deine Stadt will auf einer großen Wiese am Stadtrand ein Gewerbegebiet bauen. "
            "Eine Fabrik und ein großes Lager sollen dort hin. Der Stadtrat muss entscheiden."),
   ("short", [
    ("🌳 Ökologie: Welche Frage muss der Stadtrat für die Umwelt stellen?",
     "Was passiert mit …?",
     "Was passiert mit den Tieren und Pflanzen auf der Wiese? Wie viel mehr Verkehr und Abgase gibt es durch die Lastwagen?"),
    ("💶 Wirtschaft: Welche Frage muss er für die Wirtschaft stellen?",
     "Wie viele …?",
     "Wie viele Arbeitsplätze entstehen? Bekommt die Stadt mehr Steuern, und lohnt sich das auf Dauer?"),
    ("👥 Soziales: Welche Frage muss er für die Menschen stellen?",
     "Was bedeutet das für …?",
     "Wie geht es den Anwohnern mit dem Lärm? Fehlt dann ein Ort zum Spazierengehen? Bekommen Leute aus der Stadt dort gute Jobs?"),
    ("💡 Dein Vorschlag: Wie könnte das Gewerbegebiet nachhaltiger werden?",
     "Man könnte …",
     "Die Fabrik bekommt Solaranlagen auf dem Dach, ein Teil der Wiese bleibt als Schutzfläche, und eine Buslinie bringt die Mitarbeiter hin."),
   ]),
  ]),

 dict(teil=TEIL2, seite="S. 238–241", min=2, title="Was kam wann?",
  task="Bring die Ereignisse in die richtige Reihenfolge. Trag 1 bis 5 ein (1 = am frühesten).",
  blocks=[
   ("gap", dict(style="list", bank=False, lines=[
     "{4} Die Agenda 21 wird beschlossen.",
     "{2} Der Club of Rome veröffentlicht „Die Grenzen des Wachstums“.",
     "{5} Die UN beschließen die Agenda 2030 mit 17 Zielen.",
     "{1} In der Forstwirtschaft gilt: Für jeden gefällten Baum wird ein neuer gepflanzt.",
     "{3} Jupp Wolter zeichnet die Karikatur „So leben wir alle Tage …“.",
   ], explain="Forstwirtschaft (18. Jahrhundert) → Club of Rome (1972) → Karikatur (1978) → Agenda 21 (1992) → Agenda 2030 (2015)")),
  ]),

 dict(teil=TEIL2, seite="T3, T4 + M2, S. 240/241", min=5, title="Agenda 21, Agenda 2030 und die 17 Ziele",
  task="Ordne zuerst zu. Trag danach bei jeder Situation die Nummer des passenden Ziels ein.",
  blocks=[
   ("rows", None, ["Agenda 21", "Agenda 2030", "beide"], [
    ("wurde 1992 von den Regierungen der meisten Staaten beschlossen", 0, "Die Agenda 21 ist von 1992."),
    ("hat 17 Ziele für nachhaltige Entwicklung", 1, "Die 17 Ziele gehören zur Agenda 2030."),
    ("soll vor allem im Kleinen, also vor Ort, umgesetzt werden", 0, "Städte und Gemeinden machen eigene Konzepte. Global denken, lokal handeln."),
    ("dazu gehört das Programm „Bildung für nachhaltige Entwicklung“ (BNE)", 1, "BNE ist Teil der Agenda 2030."),
    ("wurde 2015 von den UN-Staats- und Regierungschefs beschlossen", 1, "Die Agenda 2030 ist von 2015."),
    ("will, dass die Menschen nachhaltig wirtschaften und handeln", 2, "Das ist das gemeinsame Ziel von beiden."),
   ]),
   ("sdg",),
   ("gap", dict(style="list", bank=False, lines=[
     "Strom kommt aus Wind und Sonne statt aus Kohle. → Ziel {7|13}",
     "Du lässt dein Handy reparieren, statt gleich ein neues zu kaufen. → Ziel {12}",
     "Du fährst öfter mit dem Fahrrad statt mit dem Auto. → Ziel {13}",
     "Es wird weniger gefischt, und es kommt kein Müll mehr ins Meer. → Ziel {14}",
     "Ein Dorf bekommt einen Brunnen mit sauberem Trinkwasser. → Ziel {6}",
     "Alle Kinder können zur Schule gehen und gut lernen. → Ziel {4}",
   ], explain="Die Ziele hängen zusammen: Strom aus Wind und Sonne ist saubere Energie (7) und gleichzeitig Klimaschutz (13).")),
  ]),

 dict(teil=TEIL2, seite="T3 + T4, S. 240", min=3, title="Global denken, lokal handeln",
  task="Was kannst du selbst tun? Beantworte die Fragen kurz.",
  blocks=[
   ("short", [
    ("Was bedeutet der Satz „Global denken, lokal handeln“? Erklär ihn in eigenen Worten.",
     "Das bedeutet …",
     "Die Probleme wie der Klimawandel betreffen die ganze Welt. Lösen kann man sie aber nur, wenn jeder vor Ort etwas tut, in der Stadt, in der Schule und zu Hause."),
    ("Nenne zwei Dinge, die du oder deine Schule tun könnt. Schreib dazu, welches der 17 Ziele passt.",
     "1. … → Ziel …",
     "1. Mit dem Fahrrad zur Schule statt mit dem Elterntaxi, dann wird weniger CO₂ ausgestoßen → Ziel 13 Klimaschutz. 2. Sachen länger benutzen oder reparieren statt Neues kaufen → Ziel 12 nachhaltiger Konsum."),
    ("Warum ist Bildung für die Agenda 2030 so wichtig?",
     "Bildung ist wichtig, weil …",
     "Nur wer die Zusammenhänge versteht, kann verantwortungsvoll entscheiden. Deshalb soll BNE das Denken und Handeln jedes Einzelnen verändern."),
   ]),
  ]),

 dict(kind="write", teil=TEIL2, seite="M1 + M2, S. 240/241", min=8,
  title="Alles hängt zusammen", op="Beurteile",
  task="die Aussage: „Das Wohl zukünftiger Generationen erfordert vernetztes Denken.“ Nutze das Dreieck der Nachhaltigkeit (M1) und die 17 Ziele (M2).",
  opinfo="<b>Beurteilen heißt:</b> Du sagst deine eigene Meinung und begründest sie mit Fakten. <b>Vernetzt denken</b> heißt: nicht nur auf eine Sache schauen, sondern darauf, wie alles zusammenhängt.",
  minlength=200, placeholder="Ich stimme der Aussage …",
  tips=["Ich stimme der Aussage zu / nicht zu, weil …", "Nach dem Dreieck der Nachhaltigkeit (M1) …", "Zum Beispiel …",
        "Auch die 17 Ziele (M2) …", "Dagegen spricht, dass …", "Trotzdem finde ich …"],
  solution=["Ich stimme der Aussage zu.",
            "Nach dem Dreieck der Nachhaltigkeit (M1) muss man Umwelt, Wirtschaft und Soziales immer zusammen betrachten. Wenn man nur auf eins achtet, leidet oft das andere. Zum Beispiel hilft es der Umwelt, Fabriken zu schließen, aber dann verlieren Menschen ihre Arbeit.",
            "Auch die 17 Ziele (M2) hängen zusammen. Saubere Energie hilft zum Beispiel auch beim Klimaschutz und beim Leben an Land und im Wasser.",
            "Dagegen spricht, dass vernetztes Denken sehr kompliziert ist und Entscheidungen dadurch länger dauern.",
            "Trotzdem finde ich es wichtig, weil es den Menschen nach uns sonst schlechter geht."],
  also="<b>Auch richtig:</b> andere Beispiele, etwa das Gewerbegebiet aus Aufgabe 09: Jobs (Wirtschaft) gegen Wiese (Umwelt) gegen Lärm für Anwohner (Soziales).",
  checks=["Am Anfang steht, ob du zustimmst oder nicht.",
          "Du erklärst das Dreieck: Umwelt, Wirtschaft und Soziales gehören zusammen.",
          "Du gibst ein Beispiel, bei dem eine Ecke auf Kosten einer anderen geht.",
          "Du zeigst an den 17 Zielen, dass sie zusammenhängen.",
          "Du nennst ein Gegenargument und schreibst am Ende ein Fazit."]),
]

# Infotexte ("Gut zu wissen") und Buchhinweise je Aufgabe, nach Titel
EXTRA = {
 "Das musst du wissen: Umwelt und Klima": ("S. 238/239 „Wir (ver-)brauchen die Umwelt“: T1 bis T4, Randspalte, M3 und M4", None),
 "Das musst du wissen: Nachhaltigkeit": ("S. 240/241 „Nachhaltig handeln“: T1 bis T4, Randspalte, M1, M2 und „Schon gewusst?“", None),
 "Wie wir die Umwelt belasten": ("S. 238, T1 „Umweltschutz ist Lebensraum“, T2 „Grenzen des Wachstums“ und Randspalte „Atmosphäre“",
   "Der Club of Rome ist eine Gruppe von Wissenschaftlern. Ihr Bericht von 1972 zeigte zum ersten Mal deutlich: Die Erde kann nicht immer mehr Menschen mit immer mehr Rohstoffen, Wasser und Nahrung versorgen."),
 "Stimmt das?": ("S. 238, Randspalte „Atmosphäre“ und „Klima“, T2 und T3",
   "Wetter ist das, was heute draußen passiert: Regen, Sonne, Wind. Klima ist der Durchschnitt über viele Jahre. Ein kalter Wintertag heißt also nicht, dass es keinen Klimawandel gibt."),
 "Eine Karikatur knacken": ("S. 238, M1 „So leben wir alle Tage …“",
   "Eine Karikatur ist eine Zeichnung, die etwas übertreibt, um Kritik zu üben. Achte immer auf Titel, Jahr, Zeichner und Beschriftungen im Bild, hier das Wort „Energievorrat“."),
 "Ursache und Folge: der Klimawandel": ("S. 238, T1 und T3, dazu der Erklärfilm „Treibhauseffekt“ (M2, Zeitreise-Code)",
   "Die Gase in der Atmosphäre wirken wie das Glas eines Gewächshauses: Sonnenlicht kommt rein, die Wärme kommt schlechter wieder raus. Je mehr CO₂ in der Luft ist, desto wärmer wird es."),
 "Wie macht man Umweltpolitik?": ("S. 238, T4 „Umweltpolitik“; S. 239, M3 und M4",
   "Das Rad M3 zeigt sechs Bereiche (Energie, Industrie, Bau, Landwirtschaft, Verkehr, Tourismus) und fünf Ebenen (lokal, regional, national, europäisch, international). Umweltschutz muss überall ansetzen."),
 "Verbieten oder fördern?": ("S. 239, M4 „Verbieten oder fördern?“ (die Sprechblasen)",
   "Verbote und Steuern wirken oft schnell, sind aber unbeliebt. Förderungen und Informationen sind freiwillig, wirken aber langsamer. Genau diese Abwägung ist der Kern der Aufgabe."),
 "Die Geschichte vom Wald": ("S. 240, T1 „Was bedeutet Nachhaltigkeit?“",
   "Die Idee dahinter ist ganz einfach: Man nimmt nur so viel Holz aus dem Wald, wie wieder nachwächst. Dann reicht der Wald für immer. Genau so soll man heute mit allen Rohstoffen umgehen."),
 "Das Dreieck der Nachhaltigkeit": ("S. 240, M1 „Das Dreieck der Nachhaltigkeit“ und Randspalte",
   "Merkhilfe: Ökologie = Natur, Ökonomie = Wirtschaft und Geld, Soziales = Menschen. Die beiden „Öko“-Wörter kommen vom griechischen „oikos“, das heißt Haus. Die Erde ist sozusagen unser Haus."),
 "Fallbeispiel: Wiese oder Gewerbegebiet?": ("S. 240, M1, und T3 (Städte und Gemeinden machen eigene Konzepte)",
   "Über so etwas entscheidet in echt der Stadtrat oder Gemeinderat. Nach der Agenda 21 sollen Städte und Gemeinden nachhaltige Konzepte für Verkehr, Firmen und Haushalte entwickeln."),
 "Was kam wann?": ("S. 238, T2 und M1; S. 240, T1, T3 und T4",
   "Merktrick: Die Agenda 21 von 1992 ist das Programm für das 21. Jahrhundert. Die Agenda 2030 von 2015 heißt so, weil ihre Ziele bis zum Jahr 2030 erreicht werden sollen."),
 "Agenda 21, Agenda 2030 und die 17 Ziele": ("S. 240, T3 und T4; S. 241, M2 und „Schon gewusst?“",
   "Niedersachsen unterstützt BNE-Schulen. Dort sollen Schülerinnen und Schüler Zusammenhänge in Natur und Gesellschaft erkennen, selbst Verantwortung übernehmen und lernen, später Zukunftsaufgaben zu lösen."),
 "Global denken, lokal handeln": ("S. 240, T3 „Die Agenda 21“ und T4 „Die Agenda 2030“",
   "Global heißt weltweit, lokal heißt vor Ort. Ein Problem wie der Klimawandel betrifft alle Länder, aber jeder Schritt passiert irgendwo ganz konkret: in deiner Stadt, deiner Schule, deinem Zuhause."),
 "Alles hängt zusammen": ("S. 240, M1; S. 241, M2 und Aufgabe 4",
   "Beispiel für vernetztes Denken: Ein Kohlekraftwerk zu schließen schützt das Klima (Ökologie), kostet aber Arbeitsplätze (Wirtschaft und Soziales). Deshalb braucht es gleichzeitig neue Jobs, etwa bei Wind- und Solarenergie."),
}

def extras(title):
    buch, info = EXTRA.get(title, (None, None))
    out = ""
    if info:
        out += f'<div class="infobox"><span class="ib">💡 Gut zu wissen</span>{e(info)}</div>'
    if buch:
        out += f'<p class="bookref"><span>📕 Im Buch nachlesen</span>{e(buch)}</p>'
    return out

SDG = [(1, "Keine Armut", "#E5243B"), (2, "Kein Hunger", "#DDA63A"), (3, "Gesundheit und Wohlergehen", "#4C9F38"),
       (4, "Hochwertige Bildung", "#C5192D"), (5, "Geschlechter-Gleichheit", "#FF3A21"), (6, "Sauberes Wasser", "#26BDE2"),
       (7, "Bezahlbare, saubere Energie", "#FCC30B"), (8, "Gute Arbeit und Wirtschaftswachstum", "#A21942"),
       (9, "Industrie, Innovation, Infrastruktur", "#FD6925"), (10, "Weniger Ungleichheiten", "#DD1367"),
       (11, "Nachhaltige Städte und Gemeinden", "#FD9D24"), (12, "Nachhaltiger Konsum und Produktion", "#BF8B2E"),
       (13, "Klimaschutz", "#3F7E44"), (14, "Leben unter Wasser", "#0A97D9"), (15, "Leben an Land", "#56C02B"),
       (16, "Frieden und Gerechtigkeit", "#00689D"), (17, "Partnerschaften", "#19486A")]

# ================================================================ Bausteine
GAP_RE = re.compile(r"\{([^}]+)\}")
SYNTAX = set("^$\\.*+?()[]{}|/")

def alt_pattern(s):
    out = []
    for ch in s:
        if ch == "ß":
            out.append("(?:ß|ss|SS)")
        elif ch.isalpha() and ch.lower() != ch.upper() and len(ch.upper()) == 1:
            out.append(f"[{ch.upper()}{ch.lower()}]")
        elif ch == " ":
            out.append("\\s+")
        elif ch in SYNTAX:
            out.append("\\" + ch)
        else:
            out.append(ch)
    return "".join(out)

def gap_input(alts, label):
    pat = "\\s*(?:" + "|".join(alt_pattern(a) for a in alts) + ")\\s*"
    w = max(len(alts[0]) + 3, 5)
    return (f'<input class="gap" type="text" required pattern="{e(pat)}" placeholder=" " style="width:{w}ch" '
            f'aria-label="{e(label)}" autocomplete="off" autocapitalize="off" autocorrect="off" spellcheck="false">'
            f'<span class="ans">{e(alts[0])}</span>')

def render_gaps(text, counter):
    parts, pos = [], 0
    for m in GAP_RE.finditer(text):
        parts.append(e(text[pos:m.start()]))
        counter[0] += 1
        parts.append(gap_input(m.group(1).split("|"), f"Lücke {counter[0]}"))
        pos = m.end()
    parts.append(e(text[pos:]))
    return "".join(parts)

def solved(text):
    parts, pos = [], 0
    for m in GAP_RE.finditer(text):
        parts.append(e(text[pos:m.start()])); parts.append(f"<b>{e(m.group(1).split('|')[0])}</b>"); pos = m.end()
    return "".join(parts) + e(text[pos:])

def opt(name, label, correct):
    cls = "vh r" if correct else "vh"
    return f'<label><input type="radio" name="{name}" class="{cls}"><span>{e(label)}</span></label>'

def mc_item(name, q, answers, right, fb):
    opts = "".join(opt(name, a, i == right) for i, a in enumerate(answers))
    return (f'<div class="item mc"><p class="q">{e(q)}</p>'
            f'<div class="opts col">{opts}</div><p class="fb">{e(fb)}</p></div>')

def row_item(name, text, choices, right, fb):
    opts = "".join(opt(name, a, i == right) for i, a in enumerate(choices))
    return (f'<div class="item row"><p class="q">{e(text)}</p>'
            f'<div class="opts seg">{opts}</div><p class="fb">{e(fb)}</p></div>')

def gap_block(g, counter):
    style = g.get("style", "text")
    texts = g["lines"] if "lines" in g else [g["text"]]
    before = counter[0]
    if style == "text":
        body = f'<p class="gaptext">{render_gaps(texts[0], counter)}</p>'
    else:
        lis = "".join(f"<li>{render_gaps(t, counter)}</li>" for t in texts)
        body = f'<ol class="{"chain" if style == "chain" else "glist"}">{lis}</ol>'
    n = counter[0] - before
    words = [m.group(1).split("|")[0] for t in texts for m in GAP_RE.finditer(t)]
    bank = ""
    if g.get("bank", True):
        chips = "".join(f"<span>{e(w)}</span>" for w in sorted(set(words), key=str.casefold))
        bank = f'<details class="tip"><summary>🧩 Hilfe: Wortkasten</summary><div class="in bank">{chips}</div></details>'
    sol_body = "".join(f"<p>{solved(t)}</p>" for t in texts)
    expl = f'<p class="expl">💡 {e(g["explain"])}</p>' if g.get("explain") else ""
    sol = (f'<details class="peek"><summary>👀 Lösung zeigen</summary><div class="in">{sol_body}{expl}</div></details>')
    return f'<div class="gapbox">{body}<p class="gapstat" data-n="{n}"></p>{bank}{sol}</div>', n

def short_block(qs):
    out = []
    for q, ph, sample in qs:
        out.append(f'''<div class="short"><p class="q">{e(q)}</p>
 <textarea class="sh" minlength="20" placeholder="{e(ph)}" aria-label="{e(q)}"></textarea>
 <p class="locked-s">🔒 Die Musterantwort kommt am Ende, wenn das Passwort eingegeben ist.</p>
 <div class="teach">{e(sample)}</div>
 <details class="peek"><summary>✅ Mit Musterantwort vergleichen</summary><div class="in"><p>{e(sample)}</p><p class="expl">Deine Antwort darf anders sein. Passt sie zur Frage und hast du einen Grund genannt?</p></div></details>
</div>''')
    return "".join(out)

def sdg_grid():
    tiles = "".join(f'<div class="sdgt" style="--c:{c}"><b>{n}</b><span>{e(t)}</span></div>' for n, t, c in SDG)
    return f'<p class="subtask">Die 17 Ziele der Agenda 2030 (M2)</p><div class="sdg">{tiles}</div><p class="subtask">Welches Ziel passt?</p>'

def learn_card(s):
    pts = "".join(f"<li>{p}</li>" for p in s["points"])
    words = "".join(f'<div class="word"><b>{e(w)}</b>{e(d)}</div>' for w, d in s["words"])
    return f'''
<section class="card learn" id="{s["id"]}">
 <div class="kicker"><span class="secnum lb">📖 Lernbox</span>{e(s["teil"])} <span class="src">· {e(s["seite"])}</span></div>
 <h2>{e(s["title"])}</h2>
 <p class="task">Lies das zuerst in Ruhe. Die Aufgaben danach bauen darauf auf. Du kannst jederzeit hierher zurückspringen.</p>
 {extras(s["title"])}
 <ol class="lpoints">{pts}</ol>
 <div class="kicker" style="margin-top:18px">Fachbegriffe</div>
 <div class="words">{words}</div>
 <div class="merke"><span>Merke</span>{e(s["merke"])}</div>
</section>'''

def write_card(n, w):
    tips = "".join(f"<li>{e(t)}</li>" for t in w["tips"])
    sol = "".join(f"<p>{e(t)}</p>" for t in w["solution"])
    also = f'<p class="also">{w["also"]}</p>' if w["also"] else ""
    checks = "".join(f'<label><input type="checkbox" class="vh"><span class="bx">✓</span><span>{e(c)}</span></label>' for c in w["checks"])
    return f"""
<section class="card write" id="a{n}">
 <div class="kicker"><span class="secnum">✍︎ {n:02d}</span>Schreibaufgabe · {e(w["teil"])} <span class="src">· {e(w["seite"])}</span></div>
 <h2>{e(w["title"])}</h2>
 <p class="task"><span class="op">{e(w["op"])}</span> &nbsp;{e(w["task"])}</p>
 <div class="opinfo">{w["opinfo"]}</div>
 {extras(w["title"])}
 <div class="teach">{sol}</div>
 <textarea class="long" aria-label="Dein Text zu Aufgabe {n}" minlength="{w["minlength"]}" placeholder="{e(w["placeholder"])}"></textarea>
 <details class="tip">
  <summary>💡 Hilfe: Satzanfänge</summary>
  <div class="in"><ul>{tips}</ul></div>
 </details>
 <div class="locked">🔒 <span><b>Musterlösung gesperrt.</b> Sie erscheint hier mit Checkliste, wenn am Ende das Passwort eingegeben ist.</span></div>
 <details class="solution">
  <summary>✅ Musterlösung und Checkliste aufklappen</summary>
  <div class="in">
   <div class="sollabel">So könnte deine Antwort aussehen</div>
   <div class="sol">{sol}{also}</div>
   <div class="sollabel">Hast du das drin? Hake ab.</div>
   <div class="check">{checks}</div>
  </div>
 </details>
</section>"""

# ================================================================ Zusammenbauen
total = 0          # alles, was automatisch geprüft wird (Antippen + Lücken)
total_gaps = 0
shorts = 0
cards, nav, plan_rows = [], [], []
num = 0
for s in SECTIONS:
    kind = s.get("kind", "question")
    if kind == "learn":
        cards.append(learn_card(s))
        nav.append(f'<a href="#{s["id"]}" class="l">📖</a>')
        plan_rows.append(f'<tr class="lr"><td><span class="pn">📖</span>Lernbox: {e(s["title"].split(": ")[1])}</td><td>lesen</td></tr>')
        continue
    num += 1
    if kind == "write":
        cards.append(write_card(num, s))
        nav.append(f'<a href="#a{num}" class="w">✍︎{num:02d}</a>')
        plan_rows.append(f'<tr class="wr"><td><span class="pn">{num:02d}</span>✍︎ {e(s["title"])}</td><td>1 Text</td></tr>')
        continue
    items, k, gaps, nshort = [], 0, [0], 0
    for b in s["blocks"]:
        t = b[0]
        if t == "note":
            items.append(f'<div class="note">{b[1]}</div>')
        elif t == "step":
            items.append(f'<div class="stephead"><span>Schritt {b[1]}</span><b>{e(b[2])}</b><em>{e(b[3])}</em></div>')
        elif t == "mc":
            k += 1; items.append(mc_item(f"a{num}-{k}", *b[1:]))
        elif t == "rows":
            if b[1]:
                items.append(f'<p class="subtask">{e(b[1])}</p>')
            wrap = []
            for text, r, fb in b[3]:
                k += 1; wrap.append(row_item(f"a{num}-{k}", text, b[2], r, fb))
            items.append(f'<div class="rows">{"".join(wrap)}</div>')
        elif t == "gap":
            h, _ = gap_block(b[1], gaps); items.append(h)
        elif t == "short":
            items.append(short_block(b[1])); nshort += len(b[1])
        elif t == "sdg":
            items.append(sdg_grid())
    n_auto = k + gaps[0]
    total += n_auto; total_gaps += gaps[0]; shorts += nshort
    what = []
    if gaps[0]: what.append(f"{gaps[0]} Lücken")
    if k: what.append(f"{k} Fragen")
    if nshort: what.append(f"{nshort} kurze Antwort{'en' if nshort > 1 else ''}")
    score = f'<div class="qscore" data-n="{n_auto}"></div>' if n_auto else ""
    cards.append(f'''
<section class="card question" id="a{num}">
 <div class="kicker"><span class="secnum">{num:02d}</span>{e(s["teil"])} <span class="src">· {e(s["seite"])}</span></div>
 <h2>{e(s["title"])}</h2>
 <p class="task">{e(s["task"])}</p>
 {extras(s["title"])}
 {"".join(items)}
 {score}
</section>''')
    nav.append(f'<a href="#a{num}">{num:02d}</a>')
    plan_rows.append(f'<tr><td><span class="pn">{num:02d}</span>{e(s["title"])}</td><td>{", ".join(what)}</td></tr>')

WRITES_N = sum(1 for s in SECTIONS if s.get("kind") == "write")
all_minutes = sum(s["min"] for s in SECTIONS)
END_MIN = 3
TOTAL_MIN = all_minutes + END_MIN

# ================================================================ Seite
CSS = r"""
:root{
 --bg:#f4f2ec;--paper:#fff;--ink:#16212e;--ink2:#2c3a4a;--muted:#647283;--line:#e5e0d5;--line2:#d6d0c2;--field:#f8f7f3;
 --navy:#101c2b;--accent:#f2a93b;--accent2:#e2732c;--accent-bg:#fff4e0;
 --leaf:#2f8f5b;--leaf-bg:#eef7f1;
 --ok:#1f8a5b;--ok-bg:#e6f5ed;--ok-line:#bfe3cf;--no:#cf3f33;--no-bg:#fdeeec;--no-line:#f4d1cc;
 --r:22px;--shadow:0 1px 2px #16212e0d,0 8px 28px -12px #16212e26;
 --display:"Bricolage Grotesque",ui-sans-serif,system-ui,sans-serif;
 --body:"Inter",system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif;
}
*{box-sizing:border-box;-webkit-tap-highlight-color:transparent}
html{scroll-behavior:smooth;scroll-padding-top:16px;-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.6 var(--body);-webkit-font-smoothing:antialiased;counter-reset:ok done}
h1,h2,h3{font-family:var(--display);letter-spacing:-.01em}
/* Kein Markieren/Kopieren von Texten der Seite. Eingabefelder bleiben normal bedienbar. */
body{-webkit-user-select:none;user-select:none;-webkit-touch-callout:none}
textarea,input.gap{-webkit-user-select:text;user-select:text;-webkit-touch-callout:default}
p{margin:0 0 12px}

/* Kopf */
header{background:var(--navy);color:#fff;position:relative;overflow:hidden;padding:52px 20px 60px}
header::before{content:"";position:absolute;inset:0;background:radial-gradient(600px 300px at 85% 10%,#f2a93b2e,transparent 70%),radial-gradient(500px 300px at 100% 100%,#2f8f5b40,transparent 70%);pointer-events:none}
.hero{max-width:1040px;margin:auto;position:relative;display:grid;grid-template-columns:1.3fr 1fr;gap:44px;align-items:center}
.chips{display:flex;flex-wrap:wrap;gap:8px}
.tag{display:inline-flex;align-items:center;background:#ffffff12;border:1px solid #ffffff26;border-radius:99px;padding:5px 12px;font-size:.78rem;font-weight:600;letter-spacing:.02em;color:#e6ecf3}
.tag.hl{background:var(--accent);border-color:var(--accent);color:var(--navy)}
h1{font-size:clamp(2.3rem,5.6vw,3.8rem);line-height:1;margin:20px 0 16px;font-weight:800;letter-spacing:-.03em}
h1 span{display:block;color:var(--accent)}
header p{max-width:540px;margin:0;color:#c4cfdc;font-size:1.06rem}
.tlcard{background:#fff;color:var(--ink);border-radius:20px;padding:20px 22px 18px;transform:rotate(1.5deg);box-shadow:0 30px 60px -20px #000a;position:relative}
.tlcard .kicker{margin-bottom:12px;padding-right:120px}
.tl{list-style:none;margin:0;padding:0;position:relative}
.tl::before{content:"";position:absolute;left:8px;top:8px;bottom:8px;width:3px;border-radius:3px;background:linear-gradient(180deg,var(--accent),var(--leaf))}
.tl li{position:relative;padding:0 0 10px 30px;font-size:.9rem;line-height:1.35;color:var(--ink2)}
.tl li:last-child{padding-bottom:0}
.tl li::before{content:"";position:absolute;left:1px;top:3px;width:17px;height:17px;border-radius:50%;background:#fff;border:3px solid var(--accent)}
.tl li:nth-child(n+3)::before{border-color:var(--leaf)}
.tl b{display:block;font-family:var(--display);font-size:1rem;color:var(--ink)}
.stamp{position:absolute;right:-14px;top:-22px;background:var(--accent);color:var(--navy);font-family:var(--display);font-weight:800;font-size:.95rem;line-height:1.15;padding:9px 13px;border-radius:14px;transform:rotate(-4deg);box-shadow:0 10px 24px -8px #0008}
.stamp small{display:block;font-family:var(--body);font-weight:600;font-size:.72rem;opacity:.75}

/* Sprungleiste */
.jump{position:sticky;top:0;z-index:30;background:#f4f2ecdf;backdrop-filter:saturate(1.4) blur(12px);-webkit-backdrop-filter:saturate(1.4) blur(12px);border-bottom:1px solid var(--line)}
.jump-in{max-width:1040px;margin:auto;padding:9px 20px;display:flex;align-items:center;gap:6px;overflow-x:auto;scrollbar-width:none}
.jump-in::-webkit-scrollbar{display:none}
.jump b{font-family:var(--display);font-size:.9rem;margin-right:6px;white-space:nowrap}
.jump a{flex:none;display:inline-grid;place-items:center;min-width:38px;height:34px;padding:0 8px;border-radius:10px;background:#fff;box-shadow:inset 0 0 0 1px var(--line2);color:var(--ink);text-decoration:none;font-weight:800;font-size:.85rem;font-variant-numeric:tabular-nums}
.jump a.w{background:var(--navy);color:#fff;box-shadow:none}
.jump a.l{background:var(--leaf-bg);box-shadow:inset 0 0 0 1px #bfe0cc}

/* Layout */
main{max-width:1040px;margin:0 auto;padding:26px 20px 70px}
.card{background:var(--paper);border:1px solid var(--line);border-radius:var(--r);padding:30px;margin:22px 0;box-shadow:var(--shadow);scroll-margin-top:64px}
.kicker{display:flex;align-items:center;flex-wrap:wrap;gap:4px 10px;font-size:.78rem;text-transform:uppercase;letter-spacing:.1em;color:var(--muted);font-weight:700;margin-bottom:8px}
.kicker .src{letter-spacing:.04em;text-transform:none;font-weight:600}
.secnum{font-family:var(--display);font-size:1.05rem;letter-spacing:0;font-weight:800;color:var(--navy);background:var(--accent);border-radius:10px;padding:3px 9px;line-height:1.3;transition:background .2s,color .2s}
h2{font-size:clamp(1.45rem,3vw,1.9rem);line-height:1.15;margin:0 0 10px;font-weight:800;letter-spacing:-.02em}
.min{display:inline-block;vertical-align:middle;font-family:var(--body);font-size:.74rem;font-weight:700;letter-spacing:0;color:var(--accent2);margin-left:4px}
.task{color:var(--ink2);margin-bottom:6px}

/* Einleitung */
.tiles{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin:18px 0}
.tile{background:var(--field);border:1px solid var(--line);border-radius:16px;padding:14px;font-size:.9rem;color:var(--ink2)}
.tile b{display:block;color:var(--ink);margin-bottom:2px}
.tile .n{display:inline-grid;place-items:center;width:26px;height:26px;border-radius:8px;background:var(--navy);color:#fff;font-size:.8rem;font-weight:800;margin-bottom:8px}
.demo{display:flex;gap:6px;flex-wrap:wrap;margin-top:8px}
.demo span{font-size:.78rem;font-weight:700;border-radius:9px;padding:4px 9px}
.callout{border:1px solid #f0dcb6;background:var(--accent-bg);padding:14px 18px;border-radius:16px;margin:18px 0}
table.plan{width:100%;border-collapse:collapse;font-size:.93rem;margin-top:4px}
table.plan td{padding:7px 6px;border-bottom:1px solid #f0dcb6}
table.plan td:nth-child(2){color:var(--muted);white-space:nowrap;text-align:right}

table.plan tr.sum td{border-bottom:0;font-weight:800;color:var(--ink)}
table.plan tr.wr td:first-child{font-weight:700}
table.plan tr.lr td:first-child{color:var(--leaf);font-weight:700}
.pn{display:inline-block;min-width:28px;font-weight:800;color:var(--accent2);font-variant-numeric:tabular-nums}
.warnsave{border:1px solid var(--no-line);background:#fdf0ee;border-radius:16px;padding:14px 18px;margin:16px 0 0}
.warnsave b{color:#a8322a}

/* Lernbox */
.learn{background:linear-gradient(180deg,var(--leaf-bg),#fff 220px);border-color:#cfe6d8}
.secnum.lb{background:var(--leaf);color:#fff}
.lpoints{list-style:none;counter-reset:lp;margin:14px 0 0;padding:0;display:grid;gap:10px}
.lpoints li{counter-increment:lp;position:relative;padding:12px 16px 12px 52px;background:#fff;border:1px solid #dcebe2;border-radius:14px;color:var(--ink2);line-height:1.55}
.lpoints li::before{content:counter(lp);position:absolute;left:14px;top:12px;width:26px;height:26px;border-radius:8px;background:var(--leaf);color:#fff;display:grid;place-items:center;font-weight:800;font-size:.85rem}
.lpoints b{color:var(--ink)}
.words{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:8px}
.word{background:#fff;border:1px dashed #b9d9c6;border-radius:12px;padding:10px 12px;font-size:.9rem;color:var(--ink2)}
.word b{display:block;color:var(--leaf);font-family:var(--display);font-size:1rem}
.merke{margin-top:16px;display:flex;gap:12px;align-items:center;background:var(--navy);color:#fff;border-radius:14px;padding:12px 16px;font-weight:700}
.merke span{flex:none;background:var(--accent);color:var(--navy);border-radius:8px;padding:2px 9px;font-size:.78rem;text-transform:uppercase;letter-spacing:.08em}

/* Infotext und Buchhinweis */
.infobox{margin:14px 0 0;background:#eef4fb;border:1px solid #cfdcec;border-left:4px solid #2f68d8;border-radius:12px;padding:10px 14px;font-size:.93rem;color:var(--ink2);line-height:1.55}
.infobox .ib{display:block;font-size:.72rem;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:#2f68d8;margin-bottom:2px}
.bookref{display:flex;flex-wrap:wrap;gap:4px 10px;align-items:baseline;margin:10px 0 0;font-size:.88rem;color:var(--muted)}
.bookref span{flex:none;font-weight:800;color:var(--ink2);background:var(--field);border:1px solid var(--line2);border-radius:8px;padding:1px 8px;font-size:.8rem}
.learn .bookref{margin-top:4px}

/* Info-Kasten, Schritte */
.note{background:var(--accent-bg);border:1px solid #f0dcb6;border-radius:14px;padding:12px 16px;margin:14px 0 0;color:var(--ink2);font-size:.95rem}
.note b{color:var(--ink)}
.stephead{display:flex;align-items:baseline;flex-wrap:wrap;gap:4px 10px;margin:22px 0 0;padding-top:16px;border-top:1px dashed var(--line2)}
.stephead span{background:var(--navy);color:#fff;border-radius:8px;padding:1px 9px;font-size:.78rem;font-weight:800}
.stephead b{font-family:var(--display);font-size:1.15rem}
.stephead em{font-style:normal;color:var(--muted);font-size:.9rem}

/* Aufgaben */
.question{counter-reset:qs qd}
.item{margin-top:14px;border:1px solid var(--line);border-radius:16px;padding:14px 16px;background:linear-gradient(180deg,#fffdf8,#fff 80px);transition:border-color .2s,background .2s}
.item .q,.short .q{font-weight:600;margin:0 0 10px;line-height:1.45}
.subtask{font-family:var(--display);font-weight:700;font-size:1.05rem;margin:24px 0 0}
.rows .item{margin-top:8px}
.vh{position:absolute;opacity:0;width:1px;height:1px;margin:0;pointer-events:none}
.opts label{position:relative;display:block;cursor:pointer}
.opts span{display:block;border-radius:12px;font-weight:600;color:var(--ink);background:var(--field);box-shadow:inset 0 0 0 1.5px var(--line2);transition:background .15s,color .15s,box-shadow .15s,opacity .15s}
.opts.col{display:grid;gap:8px}
.opts.col span{padding:12px 16px 12px 44px;position:relative;line-height:1.4}
.opts.col span::before{content:"";position:absolute;left:14px;top:50%;width:18px;height:18px;margin-top:-9px;border-radius:50%;box-shadow:inset 0 0 0 2px var(--line2);background:#fff}
.opts.seg{display:flex;flex-wrap:wrap;gap:6px}
.opts.seg span{padding:9px 14px;font-size:.9rem;text-align:center;min-width:52px}
input:focus-visible+span{outline:3px solid var(--accent);outline-offset:2px}

/* Auswertung erst nach dem Passwort: sperren, auflösen, erklären */
.opts input:checked+span{background:var(--navy);color:#fff;box-shadow:none}
.opts.col input:checked+span::before{background:var(--accent);box-shadow:inset 0 0 0 4px #fff}
body:has(#pin:valid) input.gap:placeholder-shown{background:var(--no-bg);border-color:var(--no)}
body:has(#pin:valid) .item:has(input:checked) label{pointer-events:none;cursor:default}
body:has(#pin:valid) .item:has(input:checked) .opts span{opacity:.45}
body:has(#pin:valid) .item:has(input:checked) input.r+span{opacity:1;background:var(--ok-bg);color:var(--ok);box-shadow:inset 0 0 0 2px var(--ok)}
body:has(#pin:valid) .item .opts input.r:checked+span{background:var(--ok);color:#fff;box-shadow:none}
body:has(#pin:valid) .item .opts input:not(.r):checked+span{opacity:1;background:var(--no);color:#fff;box-shadow:none}
body:has(#pin:valid) .item:has(input:checked) .opts.col input.r+span::before{content:"✓";display:grid;place-items:center;font-size:.72rem;font-weight:900;color:#fff;background:var(--ok);box-shadow:none}
body:has(#pin:valid) .item .opts.col input.r:checked+span::before{background:#fff;color:var(--ok)}
body:has(#pin:valid) .item .opts.col input:not(.r):checked+span::before{content:"✗";display:grid;place-items:center;font-size:.72rem;font-weight:900;color:var(--no);background:#fff;box-shadow:none}
body:has(#pin:valid) .opts.seg input.r:checked+span::before{content:"✓ "}
body:has(#pin:valid) .opts.seg input:not(.r):checked+span::before{content:"✗ "}
body:has(#pin:valid) .item:has(input.r:checked){border-color:var(--ok-line);background:#f6fbf8}
body:has(#pin:valid) .item:has(input:not(.r):checked){border-color:var(--no-line);background:#fffaf9}
.fb{display:none;margin:10px 0 0;font-size:.93rem;color:var(--ink2);line-height:1.5}
body:has(#pin:valid) .item:has(input:checked) .fb{display:block}
.fb::before{font-weight:800;margin-right:4px}
body:has(#pin:valid) .item:has(input.r:checked) .fb::before{content:"✓ Richtig!";color:var(--ok)}
body:has(#pin:valid) .item:has(input:not(.r):checked) .fb::before{content:"✗ Leider falsch.";color:var(--no)}

/* Lückentext */
.gapbox{margin-top:14px;border:1px solid var(--line);border-radius:16px;padding:16px 18px;background:linear-gradient(180deg,#fffdf8,#fff 80px)}
.gaptext{line-height:2.4;margin:0}
input.gap{font:inherit;font-weight:700;font-size:16px;color:var(--ink);background:var(--field);border:0;border-bottom:2.5px solid var(--line2);border-radius:8px 8px 0 0;padding:1px 6px;margin:0 2px;text-align:center;max-width:100%;transition:background .15s,border-color .15s,color .15s;vertical-align:baseline}
input.gap:focus{outline:0;background:#fff;border-color:var(--navy);box-shadow:0 0 0 3px #f2a93b40}
body:has(#pin:valid) input.gap:valid{background:var(--ok-bg);border-color:var(--ok);color:var(--ok)}
body:has(#pin:valid) input.gap:not(:placeholder-shown):not(:focus):invalid{background:var(--no-bg);border-color:var(--no);color:var(--no)}
.chain{list-style:none;margin:0;padding:0;display:grid;gap:0}
.chain li{position:relative;background:#fff;border:1px solid var(--line2);border-radius:12px;padding:8px 14px;line-height:2.2}
.chain li+li{margin-top:26px}
.chain li+li::before{content:"↓";position:absolute;left:50%;top:-25px;transform:translateX(-50%);font-weight:900;color:var(--accent2);font-size:1.1rem;line-height:24px}
body:has(#pin:valid) .chain li:has(input.gap:valid){border-color:var(--ok-line);background:#f6fbf8}
.glist{list-style:none;margin:0;padding:0;display:grid;gap:8px}
.glist li{background:#fff;border:1px solid var(--line);border-radius:12px;padding:6px 12px;line-height:2.2}
body:has(#pin:valid) .glist li:has(input.gap:valid){border-color:var(--ok-line);background:#f6fbf8}
.glist input.gap{width:5ch!important}
.gapstat{display:none;margin:12px 0 0;font-size:.85rem;font-weight:700;color:var(--muted)}
.gapbox{counter-reset:gr}
.gapstat::after{content:counter(gr) " von " attr(data-n) " Lücken richtig"}
.bank{display:flex;flex-wrap:wrap;gap:6px}
.bank span{background:#fff;border:1px solid #ecc98a;border-radius:9px;padding:3px 10px;font-weight:700;font-size:.9rem}
details.peek{display:none;border:1px solid var(--line);background:var(--field)}
body:has(#pin:valid) details.peek,body:has(#pin:valid) .gapstat{display:block}
details.peek summary{color:var(--ink2)}
details.peek .in{padding:0 16px 12px;font-size:.95rem}
details.peek .in p{margin:0 0 8px}
details.peek b{color:var(--ok)}
.expl{color:var(--muted);font-size:.9rem}

/* Kurzantwort */
.short{margin-top:14px;border:1px solid var(--line);border-radius:16px;padding:14px 16px;background:#fff}
textarea.sh{min-height:96px}
.locked-s{display:none;margin:10px 0 0;font-size:.88rem;color:var(--muted)}
.locked-s{display:block}
body:has(#pin:valid) .locked-s{display:none}
.short:has(textarea:valid:not(:placeholder-shown)){border-color:#cfe6d8}

/* 17 Ziele */
.sdg{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:6px;margin-top:10px}
.sdgt{background:var(--c);color:#fff;border-radius:10px;padding:8px 10px;display:flex;gap:8px;align-items:center;font-size:.8rem;font-weight:700;line-height:1.2;min-height:52px}
.sdgt b{font-family:var(--display);font-size:1.4rem;line-height:1;min-width:26px}
.sdgt[style*="FCC30B"]{color:var(--navy)}

/* Zählen (CSS-Zähler statt Skript) */
.opts input:checked{counter-increment:done qd}
.opts input.r:checked{counter-increment:done qd ok qs}
input.gap:not(:placeholder-shown){counter-increment:done qd}
.gapbox input.gap:valid{counter-increment:done qd ok qs gr}
.qscore{margin-top:16px;display:flex;align-items:center;gap:10px;font-weight:700;font-size:.9rem;color:var(--muted)}
.qscore::before{content:"";flex:1;height:1px;background:var(--line)}
.qscore::after{content:counter(qd) " von " attr(data-n) " beantwortet";font-variant-numeric:tabular-nums}
body:has(#pin:valid) .qscore::after{content:counter(qd) " von " attr(data-n) " beantwortet · " counter(qs) " richtig"}

/* Schreibaufgabe */
.op{display:inline-block;background:var(--navy);color:#fff;border-radius:8px;padding:1px 8px;font-size:.85rem;font-weight:800;letter-spacing:.02em}
.opinfo{font-size:.9rem;color:var(--ink2);background:var(--field);border:1px solid var(--line);border-radius:14px;padding:10px 14px;margin:12px 0}
textarea{width:100%;min-height:260px;border:0;border-radius:14px;padding:14px 16px;font:inherit;font-size:16px;line-height:1.6;color:var(--ink);background:var(--field);box-shadow:inset 0 0 0 1px var(--line2);resize:vertical;field-sizing:content}
textarea::placeholder{color:#9aa4ae}
textarea:focus{outline:0;background:#fff;box-shadow:inset 0 0 0 1.5px var(--navy),0 0 0 4px #f2a93b40}
.write .secnum{background:var(--navy);color:#fff}
.write:has(textarea:not(:placeholder-shown)) .secnum{background:var(--ok);color:#fff}
.also{font-size:.9rem;color:#b9c6d4;border-top:1px solid #ffffff1a;padding-top:10px;margin-top:4px!important}
.also b{color:#fff}
details{border-radius:14px;margin:14px 0 0}
details summary{cursor:pointer;font-weight:700;list-style:none;display:flex;align-items:center;gap:10px;padding:12px 16px;border-radius:14px}
details summary::-webkit-details-marker{display:none}
details summary::after{content:"+";margin-left:auto;font-size:1.2rem;line-height:1;font-weight:500}
details[open] summary::after{content:"–"}
details.tip{border:1px dashed #ecc98a;background:var(--accent-bg)}
details.tip summary{color:#93600f}
details.tip .in{padding:0 16px 12px;font-size:.93rem}
details.tip ul{margin:0;padding-left:20px}details.tip li{margin:3px 0}
details.solution{background:var(--navy);color:#dfe6ee}
details.solution summary{color:#fff}
details.solution .in{padding:2px 18px 18px}
details.solution .in p{margin:0 0 10px}
.sol{background:#ffffff0d;border:1px solid #ffffff1a;border-radius:12px;padding:14px 16px;margin-bottom:14px}
.sol p:last-child{margin-bottom:0}
.sollabel{font-size:.72rem;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:var(--accent);margin:4px 0 8px}
.check{display:grid;gap:6px}
.check label{display:flex;gap:10px;align-items:flex-start;cursor:pointer;background:#ffffff0d;border:1px solid #ffffff1a;border-radius:12px;padding:10px 12px;font-size:.93rem;position:relative}
.check .bx{flex:none;display:inline-grid;place-items:center;width:22px;height:22px;border-radius:7px;border:1.5px solid #ffffff50;font-size:.8rem;font-weight:900;color:transparent;margin-top:1px}
.check input:checked+.bx{background:var(--ok);border-color:var(--ok);color:#fff}
.check label:has(input:checked){border-color:#1f8a5b88}
.locked{display:none;gap:10px;align-items:flex-start;margin:14px 0 0;padding:12px 16px;border-radius:14px;background:var(--field);border:1px dashed var(--line2);color:var(--ink2);font-size:.93rem}
.locked{display:flex}
body:has(#pin:valid) .locked{display:none}
details.solution{display:none}
body:has(#pin:valid) details.solution{display:block}
body:has(#pin:valid) .question input,body:has(#pin:valid) .question textarea,body:has(#pin:valid) .write textarea,body:has(#pin:valid) .question .opts label{pointer-events:none;cursor:default}

/* Ende */
#ende{background:var(--navy);color:#dfe6ee;border-color:var(--navy)}
#ende h2{color:#fff}#ende .kicker{color:#9fb0c2}
.result{display:none;align-items:baseline;gap:12px;flex-wrap:wrap;margin:6px 0 18px}
.result .big{font-family:var(--display);font-weight:800;font-size:3rem;line-height:1;color:var(--accent);font-variant-numeric:tabular-nums}
body:has(#pin:valid) .result{display:flex}
.result .big::after{content:counter(ok)}
.result .of{font-size:1.1rem;color:#fff;font-weight:700}
.result .of::after{content:" · " counter(done) " bearbeitet";color:#9fb0c2;font-weight:600;font-size:.95rem}
.onlyend{background:var(--accent);color:var(--navy);border-radius:14px;padding:12px 16px;margin:6px 0 14px;font-size:.98rem}
.steps{list-style:none;padding:0;margin:0;display:grid;gap:8px}
.steps li{display:flex;gap:12px;align-items:flex-start;background:#ffffff0d;border:1px solid #ffffff1a;border-radius:12px;padding:11px 14px}
.steps .sn{flex:none;display:inline-grid;place-items:center;width:28px;height:28px;border-radius:9px;background:var(--accent);color:var(--navy);font-weight:800}
.steps b{color:#fff}
.again{margin-top:22px;border-top:1px solid #ffffff1f;padding-top:18px}
.again p{font-size:.9rem;color:#9fb0c2}
button[type=reset]{border:0;border-radius:12px;background:transparent;color:#f3a69e;box-shadow:inset 0 0 0 1.5px #f3a69e66;padding:12px 18px;font:inherit;font-weight:700;cursor:pointer}
footer{text-align:center;color:var(--muted);font-size:.84rem;padding:10px 20px 96px}

/* Passwort */
.pinbox{background:#ffffff0d;border:1px solid #ffffff26;border-radius:16px;padding:16px 18px;margin:4px 0 18px}
.pinbox label{display:block;font-weight:800;color:#fff;margin-bottom:8px}
.pinbox p{font-size:.9rem;color:#9fb0c2;margin:8px 0 0}
#pin{font:inherit;font-size:1.2rem;font-weight:800;letter-spacing:.08em;width:min(100%,16ch);padding:8px 10px;border:0;border-radius:12px;background:#fff;color:var(--navy);-webkit-user-select:text;user-select:text}
#pin:focus{outline:3px solid var(--accent)}
#pin:valid{background:var(--ok);color:#fff}
.pinok{display:none;color:#7fd3a6;font-weight:800;margin-left:10px}
body:has(#pin:valid) .pinok{display:inline}
body:has(#pin:valid) .pinbox p{display:none}
.notyet{display:block}
body:has(#pin:valid) .notyet{display:none}
.notyet{background:var(--accent-bg);border:1px solid #f0dcb6;color:var(--ink2);border-radius:14px;padding:10px 14px;font-size:.9rem;margin:12px 0 0}

/* Lösungsansicht für Lehrkräfte */
.ans,.teach{display:none}
details.teacher{margin-top:22px;border:1px solid #ffffff26;background:#ffffff08}
details.teacher summary{color:#c4cfdc}
details.teacher .in{padding:0 16px 14px}
details.teacher label{display:block;font-weight:800;color:#fff;margin-bottom:8px}
details.teacher p{font-size:.88rem;color:#9fb0c2;margin:8px 0 0}
#lehrer{font:inherit;font-size:1.1rem;font-weight:800;width:min(100%,16ch);padding:8px 10px;border:0;border-radius:12px;background:#fff;color:var(--navy);-webkit-user-select:text;user-select:text}
#lehrer:focus{outline:3px solid var(--accent)}
#lehrer:valid{background:#2f68d8;color:#fff}
.lehrok{display:none;color:#9cc0ff;font-weight:800;margin-left:10px}
body:has(#lehrer:valid) .lehrok{display:inline}
body:has(#lehrer:valid) input.gap,body:has(#lehrer:valid) textarea{display:none!important}
body:has(#lehrer:valid) .ans{display:inline-block;font-weight:800;color:var(--ok);background:var(--ok-bg);border-bottom:2.5px solid var(--ok);border-radius:8px 8px 0 0;padding:1px 8px;margin:0 2px;line-height:1.5}
body:has(#lehrer:valid) .teach{display:block;background:var(--ok-bg);border:1px solid var(--ok-line);border-left:4px solid var(--ok);border-radius:12px;padding:12px 16px;color:var(--ink)}
body:has(#lehrer:valid) .teach p{margin:0 0 10px}body:has(#lehrer:valid) .teach p:last-child{margin:0}
body:has(#lehrer:valid) .teach::before{content:"Musterlösung";display:block;font-size:.72rem;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:var(--ok);margin-bottom:4px}
body:has(#lehrer:valid) .question label{pointer-events:none}
body:has(#lehrer:valid) .opts span{opacity:.4!important;background:var(--field)!important;color:var(--ink)!important;box-shadow:inset 0 0 0 1.5px var(--line2)!important}
body:has(#lehrer:valid) .opts input.r+span{opacity:1!important;background:var(--ok)!important;color:#fff!important;box-shadow:none!important}
body:has(#lehrer:valid) .opts.seg input+span::before{content:""!important}
body:has(#lehrer:valid) .opts.seg input.r+span::before{content:"✓ "!important}
body:has(#lehrer:valid) .opts.col input+span::before{content:""!important;background:#fff!important;box-shadow:inset 0 0 0 2px var(--line2)!important}
body:has(#lehrer:valid) .opts.col input.r+span::before{content:"✓"!important;display:grid;place-items:center;font-size:.72rem;font-weight:900;color:var(--ok)!important;background:#fff!important;box-shadow:none!important}
body:has(#lehrer:valid) .item{border-color:var(--ok-line)!important;background:#f6fbf8!important}
body:has(#lehrer:valid) .fb{display:block!important}
body:has(#lehrer:valid) .fb::before{content:"Lösung:"!important;color:var(--ok)!important}
body:has(#lehrer:valid) details.peek{display:block}
body:has(#lehrer:valid) .short details.peek,body:has(#lehrer:valid) .gapstat,body:has(#lehrer:valid) .qscore,body:has(#lehrer:valid) .locked,body:has(#lehrer:valid) .locked-s,body:has(#lehrer:valid) .result,body:has(#lehrer:valid) .notyet,body:has(#lehrer:valid) details.tip{display:none!important}
body:has(#lehrer:valid) .write details.solution{display:block}
body:has(#lehrer:valid) .pill .p1{display:none!important}
body:has(#lehrer:valid) .pill .p2::after{content:"👩‍🏫 Lösungsansicht"}
body:has(#lehrer:valid) .chain li,body:has(#lehrer:valid) .glist li{border-color:var(--ok-line);background:#f6fbf8}

/* Zähler-Pille unten */
.pill{pointer-events:none;position:fixed;left:50%;bottom:14px;transform:translateX(-50%);z-index:40;background:var(--navy);color:#fff;border-radius:99px;padding:9px 18px;font-size:.88rem;font-weight:700;box-shadow:0 10px 30px -8px #000a;white-space:nowrap;display:flex;gap:14px;font-variant-numeric:tabular-nums}
.pill .p1{display:none}
body:has(#pin:valid) .pill .p1{display:inline}
.pill .p1::after{content:"✓ " counter(ok) " richtig";color:#7fd3a6}
.pill .p2::after{content:counter(done) " bearbeitet"}

@media(pointer:coarse){.opts.seg span{padding:11px 15px}.opts.col span{padding-top:14px;padding-bottom:14px}}
@media(prefers-reduced-motion:reduce){*{transition:none!important}html{scroll-behavior:auto}}
@media(max-width:900px){
 .hero{grid-template-columns:1fr;gap:34px}.tlcard{max-width:420px;width:92%;margin:0 auto}
 .tiles{grid-template-columns:1fr 1fr}
}
@media(max-width:640px){
 header{padding:38px 16px 50px}
 main{padding:16px 16px 50px}
 .jump-in{padding:8px 16px}.jump b{display:none}
 .card{padding:20px;border-radius:20px}
 .item,.gapbox,.short{padding:12px 13px}
 .tiles{grid-template-columns:1fr}
 table.plan td:nth-child(2){display:none}
 .lpoints li{padding-left:46px}
 .pill{font-size:.8rem;gap:10px;padding:8px 14px}
}
"""
CSS = CSS.replace("TOTAL", str(total))


page = f"""<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Lerntrainer Umwelt und Nachhaltigkeit – Politik Klasse 10</title>
<style>{CSS}</style>
</head>
<body>
<form autocomplete="off">
<button type="submit" disabled hidden aria-hidden="true"></button>
<header>
 <div class="hero">
  <div>
   <div class="chips"><span class="tag hl">Politik</span><span class="tag">Jahrgang 10</span><span class="tag">Realschule Niedersachsen</span><span class="tag">Lern- und Testtrainer</span></div>
   <h1>Fit für die Arbeit <span>Umwelt und Nachhaltigkeit</span></h1>
   <p>Klimawandel, Umweltpolitik, das Dreieck der Nachhaltigkeit und die Agenda 2030. Erst liest du in der Lernbox, dann bearbeitest du alles. Ganz am Ende wird mit einem Passwort ausgewertet.</p>
  </div>
  <div class="tlcard" aria-label="Zeitleiste">
   <div class="kicker">Auf einen Blick</div>
   <ol class="tl">
    <li><b>18. Jahrhundert</b>Idee der Nachhaltigkeit im Wald</li>
    <li><b>1972</b>Club of Rome: „Die Grenzen des Wachstums“</li>
    <li><b>1992</b>Agenda 21: global denken, lokal handeln</li>
    <li><b>2015</b>Agenda 2030 mit 17 Zielen</li>
   </ol>
   <div class="stamp">Schritt für Schritt<small>mit Lernboxen und Hilfen</small></div>
  </div>
 </div>
</header>

<nav class="jump" aria-label="Aufgaben"><div class="jump-in"><b>Springe zu</b>{"".join(nav)}<a href="#ende">🔑</a></div></nav>

<main>
<section class="card">
 <div class="kicker">So funktioniert's</div>
 <h2>Lesen, üben, verstehen</h2>
 <div class="tiles">
  <div class="tile"><span class="n">1</span><b>Lesen und lernen</b>Vor jedem Teil steht eine grüne 📖 Lernbox. In den Aufgaben gibt es 💡 Infotexte, und bei 📕 steht, wo du im Buch nachlesen kannst.</div>
  <div class="tile"><span class="n">2</span><b>Alles bearbeiten</b>Füll die Lücken aus, tipp Antworten an und schreib deine Texte. Ändern kannst du bis zum Schluss.</div>
  <div class="tile"><span class="n">3</span><b>Hilfe nutzen</b>Wenn du nicht weiterweißt: Schau in die 📖 Lernbox oder öffne den 🧩 Wortkasten.</div>
  <div class="tile"><span class="n">4</span><b>Am Ende prüfen</b>Ganz unten gibst du das 🔑 Passwort ein. Dann siehst du auf einmal, was richtig und falsch ist, mit Erklärungen und Musterlösungen.
   <div class="demo"><span style="background:var(--ok);color:#fff">✓ richtig</span><span style="background:var(--no);color:#fff">✗ falsch</span></div></div>
 </div>
 <div class="callout">
  <div class="kicker" style="margin-bottom:4px">Überblick</div>
  <table class="plan">
   {"".join(plan_rows)}
   <tr><td><span class="pn">📸</span>Ergebnis ansehen, Screenshots</td><td></td></tr>
  </table>
 </div>
 <div class="warnsave"><b>Wichtig:</b> Diese Seite speichert nicht. Wenn du sie schließt, sind deine Antworten weg. Mach am Ende Screenshots von deinem Ergebnis und deinen Texten. Die Anleitung steht ganz unten.</div>
</section>
{"".join(cards)}

<section class="card" id="ende">
 <div class="kicker">Ganz am Ende · Dein Ergebnis</div>
 <h2>🔑 Auswerten</h2>
 <div class="pinbox">
  <label for="pin">Passwort eingeben</label>
  <input id="pin" type="password" required pattern="PIN_PATTERN" placeholder="Passwort" autocomplete="off" autocapitalize="off" autocorrect="off" spellcheck="false" aria-label="Passwort zum Auswerten"><span class="pinok">✓ Ausgewertet! Scroll nach oben und schau dir alles an.</span>
  <p>Erst eingeben, wenn du mit allem fertig bist. Danach kannst du nichts mehr ändern, und alle Lösungen werden sichtbar.</p>
 </div>
 <div class="result"><span class="big"></span><span class="of">von {total} richtig</span></div>
 <div class="notyet">Noch nicht ausgewertet. Du hast bisher die Teile bearbeitet, die in der Leiste unten gezählt werden.</div>
 <h2 style="margin-top:22px">📸 Ergebnis sichern</h2>
 <div class="onlyend"><b>Die Seite speichert nichts.</b> Mach die Screenshots, bevor du sie schließt.</div>
 <ol class="steps">
  <li><span class="sn">1</span><span>Mach einen <b>Screenshot</b> von diesem Ergebnis: obere Taste und Lauter-Taste gleichzeitig drücken. Bei iPads mit Home-Taste: obere Taste und Home-Taste.</span></li>
  <li><span class="sn">2</span><span>Scrolle zu den <b>{WRITES_N} Schreibaufgaben</b> (✍︎ in der Leiste oben) und mach von jedem Text einen Screenshot. Achte darauf, dass er ganz zu sehen ist.</span></li>
  <li><span class="sn">3</span><span>Scroll durch die Aufgaben. Wo etwas <b>rot</b> ist, lies die Erklärung und die Lösung und schau nochmal in die 📖 Lernbox.</span></li>
  <li><span class="sn">4</span><span>Öffne die <b>Fotos-App</b> und prüfe, ob alles gut lesbar ist. Dann kannst du die Seite schließen.</span></li>
 </ol>
 <details class="teacher">
  <summary>👩‍🏫 Für Lehrkräfte: Lösungsansicht</summary>
  <div class="in">
   <label for="lehrer">Lehrer-Passwort</label>
   <input id="lehrer" type="password" required pattern="LEHRER_PATTERN" placeholder="Passwort" autocomplete="off" autocapitalize="off" autocorrect="off" spellcheck="false" aria-label="Lehrer-Passwort für die Lösungsansicht"><span class="lehrok">✓ Lösungsansicht an. Alle Aufgaben sind gelöst und ausgefüllt.</span>
   <p>Zeigt alle Aufgaben gelöst an, mit Musterantworten und Musterlösungen. Zum Ausschalten das Passwort wieder löschen.</p>
  </div>
 </details>
 <div class="again">
  <p>Nochmal üben? Der Knopf löscht alle Antworten <b>und deine Texte</b>. Mach vorher die Screenshots!</p>
  <button type="reset">↺ Alles löschen und neu anfangen</button>
 </div>
</section>

<footer>Politik · Umwelt und Wirtschaft: Wir (ver-)brauchen die Umwelt · Nachhaltig handeln · S. 238–241</footer>
</main>
</form>
<div class="pill" aria-hidden="true"><span class="p1"></span><span class="p2"></span></div>
NOPASTE_SCRIPT
</body>
</html>
"""
NOPASTE = r"""<script>
// Einfügen verhindern: kein Einfügen aus der Zwischenablage und kein Hineinziehen von Text, in keinem Feld.
(function(){
 function stop(ev){ev.preventDefault();ev.stopPropagation();}
 ["paste","drop","dragover"].forEach(function(t){document.addEventListener(t,stop,true);});
 // Nach der Auswertung (oder in der Lösungsansicht) lassen sich die Antworten nicht mehr ändern.
 function locked(){var a=document.getElementById("pin"),b=document.getElementById("lehrer");return (a&&a.value&&a.validity.valid)||(b&&b.value&&b.validity.valid);}
 function inTask(t){return t&&t.closest&&t.closest(".question,.write");}
 document.addEventListener("click",function(ev){if(locked()&&inTask(ev.target)&&ev.target.closest(".opts")){stop(ev);}},true);
 document.addEventListener("keydown",function(ev){if(locked()&&inTask(ev.target)&&ev.target.type==="radio"){stop(ev);}},true);
 document.addEventListener("beforeinput",function(ev){if(locked()&&inTask(ev.target)){stop(ev);}},true);
 document.addEventListener("beforeinput",function(ev){
  if(ev.inputType==="insertFromPaste"||ev.inputType==="insertFromPasteAsQuotation"||ev.inputType==="insertFromDrop"||ev.inputType==="insertFromYank"){stop(ev);}
 },true);
})();
</script>"""
page = page.replace("NOPASTE_SCRIPT", NOPASTE)
page = page.replace("PIN_PATTERN", e("\\s*" + alt_pattern(PASSWORT) + "\\s*"))
page = page.replace("LEHRER_PATTERN", e("\\s*" + alt_pattern(LEHRER) + "\\s*"))
OUT.write_text(page, encoding="utf-8")
(HERE / "index.html").write_text(page, encoding="utf-8")  # für GitHub Pages
print(f"{OUT.name}: {total} prüfbare Aufgaben ({total_gaps} Lücken), {shorts} kurze Antworten, {WRITES_N} Texte, {len(page)//1024} KB")
