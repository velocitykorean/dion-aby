"""Channel curriculum + thin wrapper around the shared story engine."""

import json
import os

import config
from metadata_engine import build_metadata
from story_engine import generate_story

NIETZSCHE_CURRICULUM = [
    {
        "id": "ep_1",
        "topic": "Friedrich Nietzsche on the Nature of Women, Love, and the Mask of Truth",
        "focus": "A profound philosophical exploration into Nietzsche's provocative aphorisms on the psychology of the sexes, the illusion of romantic possession, the pathos of distance, and why he declared that truth itself is a woman.",
        "thumbnail_title_1": "THE ENIGMA OF WOMAN",
        "thumbnail_title_2": "TRUTH & DESIRE",
        "thumbnail_hook": "Why Truth Refuses to be Possessed",
        "acts": [
            ("Act 1: Supposing Truth is a Woman — The Philosophy of the Mask", "Unpacking the preface to Beyond Good and Evil, the nature of dogmatism, and the art of veiling."),
            ("Act 2: The Will to Power in Love — Possession vs. Devotion", "Romantic passion as the instinct of possession, the illusion of selflessness, and the longing for an equal adversary."),
            ("Act 3: Nature, Sentimentality, and Modern Illusions", "Nietzsche's critique of domestic pacification, superficial equality, and the loss of instinctual tension."),
            ("Act 4: The Pathos of Distance — The Sacred Tension of the Sexes", "Zarathustra's riddles, why intimacy without distance breeds contempt, and the necessity of danger and play."),
            ("Act 5: Amor Fati — Embracing the Untamed Will", "Transcending resentment, accepting the tragic beauty of human nature, and loving fate as it is.")
        ]
    },
    {
        "id": "ep_2",
        "topic": "The Psychology of Resentment: How the Weak Conquered the Strong",
        "focus": "An in-depth inquiry into Nietzsche's On the Genealogy of Morals, slave morality, and the subterranean poison of ressentiment.",
        "thumbnail_title_1": "THE HIDDEN POISON",
        "thumbnail_title_2": "OF RESENTMENT",
        "thumbnail_hook": "How Envy Became Morality",
        "acts": [
            ("Act 1: The Birth of Master and Slave Morality", "Noble values versus reactive morality, good and bad versus good and evil."),
            ("Act 2: The Subterranean Venom of Ressentiment", "How repressed impotence and vengeance mutate into counterfeit virtue."),
            ("Act 3: The Ascetic Ideal and Guilt", "The historical origins of bad conscience, debtor-creditor memory, and self-punishment."),
            ("Act 4: The Modern Herd and the Last Man", "The triumph of comfort, safetyism, and egalitarian mediocrity."),
            ("Act 5: The Antidote: Sovereign Individuality", "The capacity to forget, the pathos of distance, and heroic self-sovereignty.")
        ]
    },
    {
        "id": "ep_3",
        "topic": "Amor Fati and The Eternal Return: The Heaviest Weight",
        "focus": "The supreme crucible of Nietzsche's thought: the demon's test of the Eternal Recurrence and the passionate love of fate.",
        "thumbnail_title_1": "THE GREATEST WEIGHT",
        "thumbnail_title_2": "THE ETERNAL RETURN",
        "thumbnail_hook": "Could You Relive Your Life Forever?",
        "acts": [
            ("Act 1: The Demon in the Loneliest Loneliness", "The thought experiment that shatters superficial escapism."),
            ("Act 2: Beyond Regret and Remorse", "Why wishing away your suffering destroys your armor; the unity of woe and joy."),
            ("Act 3: Amor Fati: Loving Fate Unconditionally", "The tragic affirmative joy of the Dionysian; necessity as beauty."),
            ("Act 4: The Cycle of Time", "Cosmic recurrence and the supreme aesthetic responsibility of each moment."),
            ("Act 5: The Heroic Affirmation of Existence", "Singing yes to all of life: 'Was that life? Once more!'")
        ]
    },
    {
        "id": "ep_4",
        "topic": "The Death of God and the Crisis of Nihilism: Overcoming the Abyss",
        "focus": "The collapse of universal dogmas, the madman's lamp in the marketplace, and forging meaning without cosmic crutches.",
        "thumbnail_title_1": "THE DEATH OF GOD",
        "thumbnail_title_2": "OVERCOMING NIHILISM",
        "thumbnail_hook": "What Happens When Truth Dies?",
        "acts": [
            ("Act 1: The Madman in the Marketplace", "Lighting lanterns in the bright morning; the murder of absolute truth."),
            ("Act 2: The Unraveling of the Horizon", "Who gave us the sponge to wipe away the entire horizon?"),
            ("Act 3: Passive vs. Active Nihilism", "Despair and resignation versus destruction as creative liberation."),
            ("Act 4: The Modern Substitutes", "Ideological dogmas, secular religions, and false idols."),
            ("Act 5: The Dawn of Self-Creation", "Becoming gods ourselves to be worthy of the deed.")
        ]
    },
    {
        "id": "ep_5",
        "topic": "Thus Spoke Zarathustra: The Three Metamorphoses and The Overman",
        "focus": "The evolutionary ascent of the human spirit from the bearing camel, to the roaring lion, to the sacred child.",
        "thumbnail_title_1": "THE OVERMAN",
        "thumbnail_title_2": "BEYOND MEDIOCRITY",
        "thumbnail_hook": "Are You a Bridge or an End?",
        "acts": [
            ("Act 1: The Camel: Bearing the Sacred Burden", "The stage of obedience, learning, and carrying heavy weights in the desert."),
            ("Act 2: The Lion: The Great 'Thou Shalt Not'", "Conquering the great dragon of moral obligation with the sacred 'I will'."),
            ("Act 3: The Child: The Sacred 'Yes'", "Innocence, play, a self-propelling wheel, and the creation of new values."),
            ("Act 4: Man as a Rope Over an Abyss", "Danger, overcoming, and why man is a bridge toward the Overman."),
            ("Act 5: The Laughter of Zarathustra", "Transcending gravity with philosophical dance and radiant lightness.")
        ]
    },
    {
        "id": "ep_6",
        "topic": "The Will to Power: The Secret Driving Engine of Life",
        "focus": "Beyond Darwinian survival: life as an insatiable desire to discharge strength, expand, and overcome resistance.",
        "thumbnail_title_1": "WILL TO POWER",
        "thumbnail_title_2": "THE DRIVE OF LIFE",
        "thumbnail_hook": "Why Survival is Not Enough",
        "acts": [
            ("Act 1: Beyond Survival: Life as Overcoming", "Critique of Darwin; life seeks not mere persistence, but expansion of power."),
            ("Act 2: The Psychology of Self-Mastery", "Power over oneself as the highest and rarest form of the Will to Power."),
            ("Act 3: Noble vs. Vulgar Power", "Cruelty as weakness; grace and magnanimity as the overflowing of strength."),
            ("Act 4: Sublimation: Turning Instincts into Art", "Channeling raw primitive drives into philosophy, science, and beauty."),
            ("Act 5: The Universe as Creative Chaos", "The cosmos as a sea of energetic forces clashing and renewing for eternity.")
        ]
    },
    {
        "id": "ep_7",
        "topic": "Apollo and Dionysus: Order, Ecstasy, and the Secret of Greek Tragedy",
        "focus": "The eternal conflict and divine marriage between the Apollonian dream of beauty and the Dionysian drunken revelry.",
        "thumbnail_title_1": "ORDER & ECSTASY",
        "thumbnail_title_2": "APOLLO & DIONYSUS",
        "thumbnail_hook": "The Secret Tension of Genius",
        "acts": [
            ("Act 1: The Two Art Deities of Greece", "Apollo the sculptor and radiant dreamer; Dionysus the god of wine and primordial unity."),
            ("Act 2: The Principium Individuationis", "The fragile boat on the raging sea; breaking through the illusion of separation."),
            ("Act 3: The Birth of Tragedy", "How Greek tragedy reconciled cosmic terror with sublime aesthetic ecstasy."),
            ("Act 4: The Death of Tragedy by Socrates", "Rationalism, optimism, and the pacification of instinctual life."),
            ("Act 5: Reawakening the Dionysian", "Infusing modern rationalism with untamed artistic ecstasy.")
        ]
    },
    {
        "id": "ep_8",
        "topic": "The Free Spirit: Solitude, Masks, and Independent Thinking",
        "focus": "The psychology of the thinker who dares to separate from his tribe, love the high mountains, and wear the mask.",
        "thumbnail_title_1": "THE FREE SPIRIT",
        "thumbnail_title_2": "SACRED SOLITUDE",
        "thumbnail_hook": "Why the Herd Fears Lone Thinkers",
        "acts": [
            ("Act 1: The Great Separation", "Breaking the chains of ancestral duty, custom, and herd comfort."),
            ("Act 2: The Art of the Mask", "Why profound minds must veil their deepest convictions in a superficial world."),
            ("Act 3: The Ice and High Mountains", "Cultivating intellectual rigor where the air is cold and the horizon wide."),
            ("Act 4: The Dangers of Solitude", "Overcoming madness, despair, and the temptation to return to the warm herd."),
            ("Act 5: The Joy of the Open Sea", "Setting sail across uncharted intellectual oceans with boundless courage.")
        ]
    }
]


def _history_records():
    records = []
    seen_files = set()
    for filename in ("published_videos.json", "history.json"):
        path = os.path.join(config.BASE_DIR, filename)
        if not os.path.exists(path):
            continue
        try:
            with open(path, "r", encoding="utf-8") as handle:
                data = json.load(handle)
        except Exception:
            continue
        if not isinstance(data, list):
            continue
        for item in data:
            if not isinstance(item, dict):
                continue
            key = item.get("video_file") or (item.get("date", "") + str(item.get("episode", "")))
            if key in seen_files:
                continue
            seen_files.add(key)
            records.append(item)
    return records


def load_history_topics():
    topics = []
    seen = set()
    for record in _history_records():
        topic = (record.get("topic") or "").strip()
        key = topic.lower()
        if topic and key not in seen:
            seen.add(key)
            topics.append(topic)
    return topics


def load_history_hashes():
    return {record["dialogue_hash"] for record in _history_records() if record.get("dialogue_hash")}


def generate_full_podcast_story(target_minutes=20.0, topic=None, ep_num=1):
    print(f"[StoryGenerator] Preparing an original episode #{ep_num} (Target: {target_minutes:.1f} mins)...")
    return generate_story(
        ep_num=ep_num,
        curriculum=NIETZSCHE_CURRICULUM,
        past_topics=load_history_topics(),
        past_hashes=load_history_hashes(),
        topic=topic,
        target_minutes=target_minutes,
    )


def generate_metadata(topic, total_duration_sec, chapters, ep_num=1, story=None):
    payload = dict(story or {})
    payload["topic"] = payload.get("topic") or topic
    payload["chapters"] = chapters
    return build_metadata(payload, total_duration_sec, ep_num)
