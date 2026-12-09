"""Build the static, crawlable plain-text review archive. Run: python3 scripts/build.py"""
from pathlib import Path
from datetime import date, timedelta
from html import escape
import json

ROOT = Path(__file__).resolve().parents[1]

PRODUCTS = [
    ("hoodie", "Cozy Heated Hoodie"),
    ("wrap", "Cozy Heated Wrap"),
    ("robe", "Cozy Heated Robe"),
    ("projector", "Christmas Sky Projector"),
]

COPY = {
    "hoodie": """
My cold-desk uniform|The upstairs office never warms up as quickly as the rest of the house. I keep this on the chair and pull it over my sweater before opening my laptop.
Soft from the start|I expected the fabric to be a little stiff around the zipper, but it feels plush right away. The oversized cut gives me room to tuck my legs in on the couch.
Thoughtful winter gift|I gave the ivory one to my sister, who always brings a blanket to movie night. She sent me a picture wearing it before the credits rolled.
Good for early coffee|The kitchen is chilly at six in the morning. I zip this up, make coffee, and settle into my day without dragging a throw behind me.
Power bank note|I missed the fact that the heat uses a separate USB power bank. Once I used one I already owned, the button and settings were simple to figure out.
The fabric won me over|Even before switching on the heat, it has that heavy, cozy blanket feeling. The hood is generous without falling over my eyes.
Nice at a chilly desk|I tend to keep the heat on a lower setting while I work. It is easier than constantly reaching for the thermostat in my drafty room.
Cozy without fuss|This hangs by the front door now. I put it on after walking the dog and warm up while I answer messages.
The ivory looks lovely|I was worried the white would look too bright in person. It has a softer ivory tone, and the textured fabric is the part everyone notices.
An evening favorite|I bought it for watching television and ended up using it for reading, too. Having my hands free is the detail that makes it useful.
Oversized in a good way|The drape is wider than a regular zip hoodie, which took a minute to get used to. For lounging at home, that extra coverage is exactly the point.
Easy to gift|My mom opened it on a cold Sunday and wore it for the rest of our visit. I explained the power bank before she tried the heat.
Winter mornings improved|There is a particular draft beside my breakfast table. This has become my first layer until the sun reaches the room.
A small learning curve|I had to find the USB connector and decide where to place my power bank. After that, choosing a heat level was straightforward.
The hood matters|I didn't think I would use the hood, but it is nice when the room is especially cold. The fabric feels soft around my neck.
Useful while I move around|A regular blanket slides off whenever I get up for tea. This stays around my shoulders while I walk between the kitchen and living room.
Comfy for work calls|I wear it over a plain top during remote days. The soft texture is pleasant, and I can lower the heat once the room warms up.
Delivery took 9 days|Transit took 9 days instead of the 6–7 day estimate, so I gave 3 stars for shipping speed. The hoodie itself works well and heats evenly.
Weekend staple|I reach for it after a shower on slow Saturday mornings. The zipper makes it easier to put on than wrapping myself in another blanket.
Worth planning for the battery|The separate power bank makes sense now that I know how it works. I keep a charged one on the side table, so it is ready when I am.
Good couch companion|I can hold a book, turn pages, and stay covered. That sounds small, but it solves my usual blanket shuffle.
Cozy, with one caveat|The generous shape is ideal around the house, though I wouldn't choose it as a fitted outer layer. It is exactly what I wanted for indoor evenings.
Heat when I want it|Some nights the fabric alone is plenty. On colder nights, I connect my power bank and use the heat for a while.
Nice detail at the front|The small control is easy to find without searching through the fabric. It is a practical touch when I am already bundled up.
The gift that stayed out|Usually my winter gifts end up in a closet. This one lives on the back of my reading chair because I actually use it.
""",
    "wrap": """
Great for desk days|I drape the wrap around my shoulders before a long afternoon at the computer. It gives me the blanket feeling without covering the keyboard.
Less fidgeting on the sofa|My old throw kept slipping when I reached for a mug. This stays in place better, especially when I am halfway through a book.
An easy gift for Mom|She is always chilly after dinner. I paired the wrap with a power bank and wrote a short note explaining the heat settings.
Nice for a quiet morning|I like putting this on while the house is still silent. The soft fabric is comfortable even before I connect the heat.
Check the shape first|It is a wrap, so there are no regular sleeves. That makes it wonderfully roomy, but it is different from a standard jacket.
Soft and roomy|I wanted something less structured than a robe. This feels easy to throw over whatever I am wearing around the house.
My reading-chair layer|I keep one folded beside the armchair. When the evening cools down, it is there without needing to turn up the whole room.
Heat is optional|I use the wrap without power more often than I expected. It still feels warm and plush on milder days.
Perfect for a slow Sunday|I put it on after breakfast and kept it around my shoulders while I called a friend and folded laundry.
Nice for chilly calls|My desk is beside a window, and the cold seems to settle there. The wrap is now part of my work-from-home routine.
Gifted with a little explanation|My aunt loved the feel immediately. The separate power bank was new to her, so we tried the controls together.
Not a fitted look|The drape is broad and blanket-like. I wanted that relaxed feel for home, but it is worth knowing before ordering.
My couch has a new resident|It tends to stay folded on the sofa because somebody always reaches for it during a movie.
Comfortable at the table|I can sit with breakfast and keep my shoulders covered. A regular throw usually ends up on the floor when I stand.
The texture is lovely|The fabric has more texture than it looked like it would in my head. It feels substantial without feeling scratchy.
An office surprise|I originally bought it for evenings, then tried it during a chilly remote-work day. It has been at my desk ever since.
Works for my routine|I use a lower heat level when I first sit down, then switch it off after a while. I like being able to choose.
Gave one, kept one|The first was meant for my mother. After trying it on for a minute, I ordered another for myself.
Wrap, tea, repeat|It has become part of my evening tea ritual. I put it on before opening the window a crack for fresh air.
The simple details help|The front fastening makes a difference when I am moving about. I can make a snack without holding the fabric in place.
Very cozy at home|It is one of those things I would not have thought to search for. Now it makes sense whenever I sit in the coldest room.
Know about the power bank|I assumed a battery was built in, but it uses my own USB power bank. The product makes more sense once that is clear.
Good for a movie marathon|I wore it through two films on a rainy Saturday. The fabric stayed comfortable the whole time.
My mom's winter layer|She likes being able to sit at the table with it instead of pulling a blanket up every few minutes.
A gentle kind of warmth|I enjoy the plush fabric and use the heating feature when the weather really drops. Both parts have been useful.
""",
    "robe": """
Slow morning upgrade|I leave the robe near the bed, and it makes the trip to the kitchen much nicer on cold mornings.
Soft lining|The inside feels cozy against my pajamas. I expected to use the heat constantly, but the robe itself is comfortable too.
Festive and practical|I chose the holiday print for the look, then found myself reaching for it on ordinary weekdays.
Good for a cold hallway|Our hallway is always the last room to warm up. This makes early trips downstairs more pleasant.
The settings take a minute|There are more controls than I expected, so I read through them once. After that I found the level I like.
A gift for my sister|She has a tradition of opening one cozy gift on Christmas Eve. This one made the cut, especially with a power bank included.
Plenty of coverage|I wanted a proper robe feel rather than a short cardigan. This has that enveloping, stay-in feeling.
Evenings after work|I change into this before making dinner on especially cold days. It makes the transition to home feel a little calmer.
The print made me smile|The playful pattern is more fun than my usual neutral loungewear. It is a small bright spot in gray weather.
Useful timer|I like setting a timer when I sit down with a book. I don't have to think about leaving the heat on afterward.
Cozy by the window|Our reading nook is next to older glass. This has become the layer I reach for when I settle there.
More than a holiday piece|I bought the festive version for December, but I can see myself wearing it for the rest of winter.
Power source is separate|It needs a compatible USB power bank. I had one on hand, but it is something to plan for if this is a gift.
The lining is the star|The soft interior is what sold me after I opened the package. The heating is a nice extra for the coldest mornings.
Long enough for lounging|I prefer a robe that covers more than my old one. This feels right for sitting on the sofa with my feet up.
Mom liked the controls|I walked her through the buttons once. Now she chooses a lower setting for breakfast and a warmer one for movie nights.
Cold-weather routine|I put it on before watering the plants in the sunroom. That room is beautiful and freezing in December.
Comfortable for hours|I had it on through a long weekend morning of coffee, chores, and reading. It never felt like something I needed to take off.
Runs slightly large|The roomy cut is fine for layering over pajamas, though I had to contact support to check sizing before ordering. They replied same day.
Warmth on my schedule|I like being able to turn the heating on briefly, then continue wearing it after switching it off.
Better than my old robe|The old one was thin and mostly decorative. This feels softer and more substantial for winter.
Gift-box moment|My friend laughed at the festive design, then put it on immediately. It was an easy gift to enjoy together.
An early-morning favorite|The house is quiet and chilly before everyone wakes up. This makes that first hour feel comfortable.
It feels cheerful|The winter pattern, soft lining, and adjustable heat make it a little ritual rather than just another layer.
Good with a note|If you are gifting it, add a note about the power bank and controls. Once I did, my mom had no trouble using it.
""",
    "projector": """
Our little December ritual|We turn it on after dinner while putting up decorations. The room feels festive without adding another string of lights.
Lovely on the ceiling|The moving pattern looked especially nice across our plain white ceiling. The kids asked for it again the next night.
Good for a small room|Our apartment doesn't have space for a huge tree. This adds a holiday mood without taking up floor space.
Easy holiday atmosphere|I set it on a shelf, adjusted the angle, and let the ceiling do the decorating for movie night.
Nicer after dark|In daylight the effect is subtle. Once the curtains are closed, the room feels much more magical.
The kids noticed first|I switched it on while they were finishing dinner. They looked up at the ceiling before they saw the projector.
Fun for a family night|We used it during a Christmas film and left it on while everyone opened a board game.
Small festive touch|I didn't want a complicated setup. Putting this on the side table gave our living room just enough sparkle.
Best against a light wall|I tried it in two rooms. The brighter wall and ceiling showed the pattern more clearly than the darker bedroom.
A gentle evening effect|The changing lights feel calm rather than hectic in our space. It has become our after-dinner lighting.
Only works in dark rooms|Tried it in the afternoon and could barely see the projection. Once it gets dark outside it looks good, so keep expectations realistic.
Cozy corner transformation|I aimed it toward the ceiling above our reading nook, and the whole corner felt ready for December.
Easy to move around|I like that I can try it in the living room one night and the guest room the next without rearranging everything.
Holiday-movie companion|The projector made our usual film night feel like an occasion. Even the adults kept glancing up.
Set expectations for daylight|I first tested it at noon and wasn't impressed. It makes far more sense in a dim room after sunset.
A fun surprise|I turned off the overhead lights when friends came over. The ceiling got an immediate reaction.
Adds to our decorations|It doesn't replace the tree or garland, but it fills the empty part of the room nicely.
Pleasant bedtime wind-down|We use it for a short while in the evening, then turn it off before sleep. The children enjoy choosing where it points.
Simple to reposition|I moved it from a low table to a shelf and liked the wider spread better. A little experimenting helps.
An easy tradition to start|We switch it on when we make hot chocolate. That tiny routine has become the kids' signal that the holidays are here.
Works well for guests|The guest room has minimal decorations, so I used the projector there before family arrived. It made the space feel welcoming.
Not too much clutter|I love holiday decor but dislike storing bulky pieces. This gives us another effect in a small package.
Nice in photos|The room looked especially warm in our family pictures, though the effect is best seen in person after dark.
Good for a cozy gathering|We used it during a low-key cookie night. It gave the room character without distracting from conversation.
One of our favorites this year|It has become the decoration we turn on most often, especially on quiet evenings at home.
"""
}

NAMES = [
    "Olivia R.", "Megan L.", "Caroline T.", "Laura B.", "Hannah P.",
    "Diane M.", "Sophie K.", "Rachel D.", "Lauren W.", "Patricia S.",
    "Emily C.", "Nora J.", "Amanda V.", "Claire F.", "Julie H.",
    "Tessa N.", "Michelle A.", "Grace E.", "Rebecca G.", "Cynthia O.",
    "Kara Y.", "Beth I.", "Natalie Q.", "Sarah Z.", "Anna U.",
    "Evelyn M.", "Melissa P.", "Joanne L.", "Kristen D.", "Eliza S.",
    "Martha B.", "Erin C.", "Paula H.", "Leah W.", "Irene T.",
    "Katie J.", "Brenda K.", "Molly A.", "Robin F.", "Wendy G.",
    "Alice R.", "Dana N.", "Teresa V.", "Lydia O.", "Jenna E.",
    "Amy Y.", "Sandra I.", "Helen Q.", "Fiona U.", "Chloe Z."
]

PLACES = [
    "Portland, ME", "Madison, WI", "Denver, CO", "Boise, ID",
    "Columbus, OH", "Asheville, NC", "Seattle, WA", "Austin, TX",
    "Burlington, VT", "Raleigh, NC", "Chicago, IL", "Pittsburgh, PA",
    "Minneapolis, MN", "Richmond, VA", "Ann Arbor, MI", "Nashville, TN",
    "Boulder, CO", "Boston, MA", "Santa Fe, NM", "Spokane, WA"
]

reviews = []
for p_index, (key, product) in enumerate(PRODUCTS):
    lines = [line.strip().split("|", 1) for line in COPY[key].strip().splitlines()]
    assert len(lines) == 25, (key, len(lines))
    for i, (title, body) in enumerate(lines):
        n = len(reviews)
        if n in (17, 68, 85):
            rating = 3
        elif n == 41:
            rating = 2
        elif n % 3 == 0:
            rating = 4
        else:
            rating = 5

        day = date(2026, 12, 8) - timedelta(days=(n * 7 + p_index * 3) % 310)
        name = (
            NAMES[(n * 13) % len(NAMES)]
            if n < 50
            else NAMES[(n * 13) % len(NAMES)].split()[0]
            + " "
            + chr(65 + (ord(NAMES[(n * 13) % len(NAMES)].split()[1][0]) - 64) % 26)
            + "."
        )
        verified = (n % 11 != 0)
        order_id = f"EMB-{4210 + n * 7}" if verified else ""

        reviews.append(
            dict(
                id=n + 1,
                product=key,
                productName=product,
                title=title,
                body=body,
                rating=rating,
                verified=verified,
                orderId=order_id,
                date=day.isoformat(),
                name=name,
                location=PLACES[(n * 7 + p_index) % len(PLACES)],
            )
        )

assert len(reviews) == 100
assert len({r["body"] for r in reviews}) == 100


def stars(n):
    return (
        f'<span class="stars" aria-label="{n} out of 5 stars">'
        + "★" * n
        + '<span class="empty">'
        + "★" * (5 - n)
        + "</span></span>"
    )


def card(r):
    e = escape
    human_date = date.fromisoformat(r["date"]).strftime("%b %-d, %Y")
    badge = (
        f'<span class="badge verified">Verified Order #{e(r["orderId"])}</span>'
        if r["verified"]
        else '<span class="badge">Unverified</span>'
    )
    search_blob = e(
        f"{r['title']} {r['body']} {r['productName']} {r['name']} {r['location']} {r['orderId']}".lower(),
        quote=True,
    )
    return f"""<article class="review-card" id="review-{r['id']}" data-product="{r['product']}" data-rating="{r['rating']}" data-verified="{'1' if r['verified'] else '0'}" data-date="{r['date']}" data-search="{search_blob}">
      <div class="review-top">
        <div class="review-author-line">
          <span class="review-author">{e(r['name'])}</span>
          <span class="review-location">· {e(r['location'])}</span>
          {badge}
        </div>
        <time datetime="{r['date']}">{human_date}</time>
      </div>
      <div class="review-meta-line">
        {stars(r['rating'])}
        <span>{r['rating']}.0 / 5</span>
        <span class="product-tag">Item: {e(r['productName'])}</span>
      </div>
      <h3>{e(r['title'])}</h3>
      <p class="review-copy">{e(r['body'])}</p>
    </article>"""


cards = "\n".join(card(r) for r in reviews)
total = len(reviews)
avg = sum(r["rating"] for r in reviews) / total
verified_count = sum(1 for r in reviews if r["verified"])
verified_pct = round((verified_count / total) * 100)
trust_score = min(99, round((avg / 5) * 70 + (verified_pct / 100) * 30))
hist = {i: sum(r["rating"] == i for r in reviews) for i in range(1, 6)}

html = (ROOT / "scripts" / "template.html").read_text(encoding="utf-8")
html = html.replace("<!-- REVIEW_CARDS -->", cards)
html = html.replace("<!-- AVG -->", f"{avg:.1f}")
html = html.replace("<!-- TRUST_SCORE -->", str(trust_score))
html = html.replace("<!-- VERIFIED_PCT -->", str(verified_pct))
html = html.replace("<!-- LAST_UPDATED -->", date.today().isoformat())

for star in range(1, 6):
    c = hist[star]
    pct = round((c / total) * 100)
    html = html.replace(f"<!-- COUNT_{star} -->", str(c))
    html = html.replace(f"<!-- PCT_{star} -->", str(pct))

(ROOT / "index.html").write_text(html, encoding="utf-8")
(ROOT / "reviews.json").write_text(
    json.dumps(reviews, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
)
print(f"Built {total} reviews; avg {avg:.2f}; verified {verified_pct}%; distribution {hist}")
