"""
              ###########
          #################
        ######         ######
      ######  ####       ######
     ###### ##            ######
     ##### ##    ###       #####
    #####       #####       #####
    #####       #####       #####
    #####        ###        #####
     #####       ###       #####
     ######     #####     ######
      ######             ######
        ######         ##########
          #################  ######
             ###########       ######
                                 ######
                                   ######
                                   ########
                                   ##  ##
                                       ##

 #     # #    # #       ####   ####  #    # #####
 #     # ##   # #      #    # #    # #   #  #    #
 #     # # #  # #      #    # #      ####   #    #
 #     # #  # # #      #    # #      #  #   #####
 #     # #   ## #      #    # #    # #   #  #   #
  #####  #    # ######  ####   ####  #    # #    #

  # Version - Alpha
  # Build   - Python (desktop + browser compatible)

  # Run on desktop:
  #   ~/.local/share/unlockr/venv/bin/python ~/Desktop/build_/python_build/build.py
  # Run in the browser:
  #   paste this file's raw GitHub link into web_runner.html
"""

import os
import sys
import time
import platform

try:
    import requests
except ImportError:
    try:
        import auto_install  # desktop helper (a stub in the browser)
        auto_install.ensure_modules({"requests": "requests"})
        import requests
    except Exception:
        print("[!] The 'requests' module is missing.")
        print("    Desktop: python3 auto_install.py   (or: pip install requests)")
        print("    Browser: reload web_runner.html, it loads requests for you.")
        sys.exit(1)


# ---------------------------------------------------------------------------
# Platform detection (works on Windows, macOS, Linux and in the browser)
# ---------------------------------------------------------------------------
IS_WEB = sys.platform == "emscripten"      # True inside Pyodide / the browser
os1 = platform.system()

# These are always defined, so nothing can raise NameError.
uses_win = (os1 == "Windows")
uses_mac = (os1 == "Darwin")
uses_unix = (os1 == "Linux")
supported = IS_WEB or uses_win or uses_mac or uses_unix

RESET = "\033[0m"
RED = "\033[31m"
YELLOW = "\033[33m"
GREEN = "\033[32m"
PURPLE = "\033[95m"
PLUS = "+"
MINUS = "-"
WARNING = "!"

TIMEOUT = 8       # seconds per request
WORKERS = 10      # parallel checks on desktop (the browser checks one at a time)
HEADERS = {"User-Agent": "Mozilla/5.0"}

# (url pattern, "not found" text, site name, checks that must agree)
SITES = [
    ('https://github.com/{}', 'Page not found', 'Github', 2),
    ('https://gitlab.com/{}', 'Page not found', 'Gitlab', 2),
    ('https://codeberg.org/{}', 'Not found', 'Codeberg', 2),
    ('https://tiktok.com/@{}', "Couldn't find this account", 'Tiktok', 2),
    ('https://www.youtube.com/@{}', "This page isn't available", 'YouTube', 3),
    ('https://reddit.com/user/{}', "This page isn't available", 'Reddit', 3),
    ('https://discord.gg/users/{}', 'Page not found', 'Discord', 3),
    ('https://quora.com/profiles/{}', "Oops! The page you were looking for doesn't exist.", 'Quora', 3),
    ('https://pastebin.com/u/{}', 'Not Found (#404)', 'Pastebin', 2),
    ('https://instagram.com/{}', "this page isn't available", 'Instagram', 3),
    ('https://www.facebook.com/{}', "isn't available", 'Facebook', 3),
    ('https://x.com/{}', "This account doesn't exist", 'X / Twitter', 2),
    ('https://xboxgamertag.com/search/{}', "doesn't exist", 'Xbox', 2),
    ('https://psnprofiles.com/{}', "couldn't find a user", 'Playstation', 2),
    ('https://gravatar.com/{}', 'not found', 'Gravatar', 3),
    ('https://about.me/{}', 'not found', 'About.me', 3),
    ('https://linktr.ee/{}', "doesn't exist", 'Linktree', 3),
    ('https://ko-fi.com/{}', 'page not found', 'Ko-fi', 3),
    ('https://www.buymeacoffee.com/{}', 'not found', 'BuyMeACoffee', 3),
    ('https://venmo.com/u/{}', 'not found', 'Venmo', 3),
    ('https://paypal.me/{}', 'not found', 'PayPal.me', 3),
    ('https://www.etsy.com/shop/{}', 'not found', 'Etsy', 3),
    ('https://www.ebay.com/usr/{}', 'not found', 'eBay', 3),
    ('https://www.fiverr.com/{}', 'not found', 'Fiverr', 3),
    ('https://gist.github.com/{}', 'not found', 'GitHub Gist', 3),
    ('https://hackerone.com/{}', 'page not found', 'HackerOne', 3),
    ('https://bugcrowd.com/{}', 'not found', 'Bugcrowd', 3),
    ('https://tryhackme.com/p/{}', 'not found', 'TryHackMe', 3),
    ('https://leetcode.com/{}', 'page not found', 'LeetCode', 3),
    ('https://www.codecademy.com/profiles/{}', 'not found', 'Codecademy', 3),
    ('https://codepen.io/{}', 'not found', 'CodePen', 3),
    ('https://jsfiddle.net/user/{}', 'not found', 'JSFiddle', 3),
    ('https://codeforces.com/profile/{}', 'not found', 'Codeforces', 3),
    ('https://www.hackerrank.com/{}', 'not found', 'HackerRank', 3),
    ('https://scratch.mit.edu/users/{}', 'not found', 'Scratch', 3),
    ('https://namemc.com/profile/{}', 'not found', 'NameMC', 3),
    ('https://lichess.org/@/{}', 'page not found', 'Lichess', 3),
    ('https://www.chess.com/member/{}', 'not found', 'Chess.com', 3),
    ('https://www.last.fm/user/{}', 'not found', 'Last.fm', 3),
    ('https://{}.bandcamp.com', 'not found', 'Bandcamp', 3),
    ('https://www.mixcloud.com/{}', 'not found', 'Mixcloud', 3),
    ('https://genius.com/{}', 'not found', 'Genius', 3),
    ('https://letterboxd.com/{}', 'not found', 'Letterboxd', 3),
    ('https://myanimelist.net/profile/{}', '404 not found', 'MyAnimeList', 3),
    ('https://anilist.co/user/{}', 'not found', 'AniList', 3),
    ('https://kitsu.io/users/{}', 'not found', 'Kitsu', 3),
    ('https://www.wattpad.com/user/{}', 'not found', 'Wattpad', 3),
    ('https://archiveofourown.org/users/{}', 'error 404', 'AO3', 3),
    ('https://{}.substack.com', 'not found', 'Substack', 3),
    ('https://disqus.com/by/{}', 'not found', 'Disqus', 3),
    ('https://{}.gumroad.com', 'not found', 'Gumroad', 3),
    ('https://www.producthunt.com/@{}', 'not found', 'Product Hunt', 3),
    ('https://wellfound.com/u/{}', 'not found', 'Wellfound', 3),
    ('https://www.slideshare.net/{}', 'not found', 'SlideShare', 3),
    ('https://www.scribd.com/{}', 'not found', 'Scribd', 3),
    ('https://issuu.com/{}', 'not found', 'Issuu', 3),
    ('https://calendly.com/{}', 'not found', 'Calendly', 3),
    ('https://trello.com/{}', 'not found', 'Trello', 3),
    ('https://hub.docker.com/u/{}', 'not found', 'Docker Hub', 3),
    ('https://pypi.org/user/{}', 'page not found', 'PyPI', 3),
    ('https://rubygems.org/profiles/{}', 'not found', 'RubyGems', 3),
    ('https://packagist.org/users/{}/', 'not found', 'Packagist', 3),
    ('https://huggingface.co/{}', '404', 'Hugging Face', 3),
    ('https://launchpad.net/~{}', 'not found', 'Launchpad', 3),
    ('https://sourceforge.net/u/{}', 'not found', 'SourceForge', 3),
    ('https://gitea.com/{}', 'not found', 'Gitea', 3),
    ('https://git.sr.ht/~{}', 'not found', 'SourceHut', 3),
    ('https://en.wikipedia.org/wiki/User:{}', 'is not registered', 'Wikipedia', 3),
    ('https://commons.wikimedia.org/wiki/User:{}', 'is not registered', 'Wikimedia Commons', 3),
    ('https://www.fandom.com/wiki/User:{}', 'not found', 'Fandom', 3),
    ('https://vk.com/{}', 'not found', 'VK', 3),
    ('https://{}.livejournal.com', 'not found', 'LiveJournal', 3),
    ('https://www.dailymotion.com/{}', 'not found', 'Dailymotion', 3),
    ('https://rumble.com/user/{}', 'not found', 'Rumble', 3),
    ('https://odysee.com/@{}', 'not found', 'Odysee', 3),
    ('https://www.bitchute.com/channel/{}', 'not found', 'BitChute', 3),
    ('https://kick.com/{}', 'not found', 'Kick', 3),
    ('https://www.speedrun.com/users/{}', 'not found', 'Speedrun.com', 3),
    ('https://osu.ppy.sh/users/{}', 'not found', 'osu!', 3),
    ('https://{}.itch.io', 'not found', 'itch.io', 3),
    ('https://gamejolt.com/@{}', 'not found', 'Game Jolt', 3),
    ('https://{}.newgrounds.com', 'not found', 'Newgrounds', 3),
    ('https://www.duolingo.com/profile/{}', 'not found', 'Duolingo', 3),
    ('https://www.myfitnesspal.com/profile/{}', 'not found', 'MyFitnessPal', 3),
    ('https://untappd.com/user/{}', 'not found', 'Untappd', 3),
    ('https://www.tripadvisor.com/members/{}', 'not found', 'TripAdvisor', 3),
    ('https://foursquare.com/{}', 'not found', 'Foursquare', 3),
    ('https://www.houzz.com/user/{}', 'not found', 'Houzz', 3),
    ('https://vsco.co/{}', 'not found', 'VSCO', 3),
    ('https://500px.com/p/{}', 'not found', '500px', 3),
    ('https://unsplash.com/@{}', 'not found', 'Unsplash', 3),
    ('https://www.pexels.com/@{}', 'not found', 'Pexels', 3),
    ('https://giphy.com/{}', 'not found', 'Giphy', 3),
    ('https://www.figma.com/@{}', 'not found', 'Figma', 3),
    ('https://{}.carrd.co', 'not found', 'Carrd', 3),
    ('https://gab.com/{}', 'not found', 'Gab', 3),
    ('https://www.minds.com/{}', 'not found', 'Minds', 3),
    ('https://flipboard.com/@{}', 'not found', 'Flipboard', 3),
    ('https://hubpages.com/@{}', 'not found', 'HubPages', 3),
    ('https://www.instructables.com/member/{}', 'not found', 'Instructables', 3),
    ('https://www.thingiverse.com/{}', 'not found', 'Thingiverse', 3),
    ('https://sketchfab.com/{}', 'not found', 'Sketchfab', 3),
    ('https://www.artstation.com/{}', 'not found', 'ArtStation', 3),
    ('https://www.ravelry.com/people/{}', 'not found', 'Ravelry', 3),
    ('https://www.codewars.com/users/{}', 'not found', 'Codewars', 3),
    ('https://exercism.org/profiles/{}', 'not found', 'Exercism', 3),
    ('https://www.freecodecamp.org/{}', 'not found', 'freeCodeCamp', 3),
    ('https://glitch.com/@{}', 'not found', 'Glitch', 3),
    ('https://observablehq.com/@{}', 'not found', 'Observable', 3),
    ('https://lobste.rs/u/{}', 'not found', 'Lobsters', 3),
    ('https://slashdot.org/~{}', 'not found', 'Slashdot', 3),
    ('https://www.metacritic.com/user/{}', 'not found', 'Metacritic', 3),
    ('https://www.discogs.com/user/{}', 'not found', 'Discogs', 3),
    ('https://audiomack.com/{}', 'not found', 'Audiomack', 3),
    ('https://forum.arduino.cc/u/{}/summary', 'exist or is private', 'Arduino Forum', 3),
    ('https://ask.fedoraproject.org/u/{}', 'exist or is private', 'Ask Fedora', 3),
    ('https://forum.dangerousthings.com/u/{}', 'exist or is private', 'BioHacking Forum', 3),
    ('https://community.bitwarden.com/u/{}/summary', 'exist or is private', 'Bitwarden Forum', 3),
    ('https://community.brave.com/u/{}/', 'exist or is private', 'Brave Community', 3),
    ('https://forum.cfx.re/u/{}/summary', 'exist or is private', 'Cfx.re Forum', 3),
    ('https://caddy.community/u/{}/summary', 'exist or is private', 'Caddy Community', 3),
    ('https://community.cartalk.com/u/{}/summary', 'exist or is private', 'Car Talk Community', 3),
    ('https://choice.community/u/{}/summary', 'exist or is private', 'Choice Community', 3),
    ('https://community.cloudflare.com/u/{}', 'exist or is private', 'Cloudflare Community', 3),
    ('https://community.cryptomator.org/u/{}', 'exist or is private', 'Cryptomator Forum', 3),
    ('https://discuss.elastic.co/u/{}', 'exist or is private', 'Elastic Discuss', 3),
    ('https://forums.envato.com/u/{}', 'exist or is private', 'Envato Forum', 3),
    ('https://forum.hackthebox.com/u/{}', 'exist or is private', 'HackTheBox Forum', 3),
    ('https://forum.hackersploit.org/u/{}', 'exist or is private', 'HackerSploit Forum', 3),
    ('https://community.icons8.com/u/{}/summary', 'exist or is private', 'Icons8 Community', 3),
    ('https://forum.ionicframework.com/u/{}', 'exist or is private', 'Ionic Forum', 3),
    ('https://discourse.joplinapp.org/u/{}', 'exist or is private', 'Joplin Forum', 3),
    ('https://discourse.jupyter.org/u/{}/summary', 'exist or is private', 'Jupyter Forum', 3),
    ('https://forum.leasehackr.com/u/{}/summary/', 'exist or is private', 'Leasehackr', 3),
    ('https://community.n8n.io/u/{}/summary', 'exist or is private', 'n8n Community', 3),
    ('https://help.nextcloud.com/u/{}/summary', 'exist or is private', 'Nextcloud Forum', 3),
    ('https://nothing.community/u/{}', 'exist or is private', 'Nothing Community', 3),
    ('https://discuss.python.org/u/{}/summary', 'exist or is private', 'Python.org Discussions', 3),
    ('https://forum.rclone.org/u/{}', 'exist or is private', 'Rclone Forum', 3),
    ('https://ruby-forum.com/u/{}/summary', 'exist or is private', 'Ruby Forums', 3),
    ('https://community.signalusers.org/u/{}', 'exist or is private', 'Signal Community', 3),
    ('https://forum.spells8.com/u/{}', 'exist or is private', 'Spells8 Forum', 3),
    ('https://forum.sublimetext.com/u/{}', 'exist or is private', 'Sublime Forum', 3),
    ('https://discourse.wicg.io/u/{}/summary', 'exist or is private', 'WICG Forum', 3),
    ('https://chaos.social/@{}', "page you are looking for isn't here", 'Chaos Social', 3),
    ('https://fosstodon.org/@{}', "page you are looking for isn't here", 'Fosstodon', 3),
    ('https://framapiaf.org/@{}', "page you are looking for isn't here", 'Framapiaf', 3),
    ('https://mamot.fr/@{}', "page you are looking for isn't here", 'Mamot', 3),
    ('https://mastodon.cloud/@{}', "page you are looking for isn't here", 'mastodon.cloud', 3),
    ('https://mastodon.social/@{}', "page you are looking for isn't here", 'mastodon.social', 3),
    ('https://mastodon.xyz/@{}', "page you are looking for isn't here", 'mastodon.xyz', 3),
    ('https://mstdn.social/@{}', "page you are looking for isn't here", 'mstdn.social', 3),
    ('https://mstdn.io/@{}', "page you are looking for isn't here", 'mstdn.io', 3),
    ('https://allmylinks.com/{}', 'Page not found', 'AllMyLinks', 3),
    ('https://aniworld.to/user/profil/{}', 'Dieses Profil ist nicht verfügbar', 'AniWorld', 3),
    ('https://discussions.apple.com/profile/{}', 'Looking for something in Apple Support Communities?', 'Apple Discussions', 3),
    ('https://blitztactics.com/{}', "That page doesn't exist", 'Blitz Tactics', 3),
    ('https://career.habr.com/{}', 'Ошибка 404', 'Career.habr', 3),
    ('https://profil.chatujme.cz/{}', 'Neexistující profil', 'Chatujme.cz', 3),
    ('https://www.clozemaster.com/players/{}', 'Player not found', 'Clozemaster', 3),
    ('https://profile.codersrank.io/user/{}/', 'not a registered member', 'Coders Rank', 3),
    ('https://codolio.com/profile/{}', 'Page Not Found | Codolio', 'Codolio', 3),
    ('https://cplusplus.com/user/{}', '404 Page Not Found', 'Cplusplus', 3),
    ('https://cults3d.com/en/users/{}/creations', 'this page is not working', 'Cults3D', 3),
    ('https://dmoj.ca/user/{}', 'No such user', 'DMOJ', 3),
    ('https://www.dealabs.com/profile/{}', 'La page que vous essayez', 'Dealabs', 3),
    ('https://forums.digitalspy.com/profile/{}', 'could not be found', 'DigitalSpy', 3),
    ('https://www.gaiaonline.com/profiles/{}', 'user does not exist', 'GaiaOnline', 3),
    ('https://hackenproof.com/hackers/{}', 'Page not found', 'HackenProof', 3),
    ('https://hive.blog/@{}', 'User Not Found', 'Hive Blog', 3),
    ('https://hubski.com/user/{}', 'No such user', 'Hubski', 3),
    ('https://lemmy.world/u/{}', '<h1>Error!</h1>', 'Lemmy.world', 3),
    ('https://www.mydramalist.com/profile/{}', 'requested page was not found', 'MyDramaList', 3),
    ('https://community.native-instruments.com/profile/{}', 'could not be found', 'NI Community Forum', 3),
    ('https://www.nitrotype.com/racer/{}', 'Race Your Friends', 'NitroType', 3),
    ('https://ourdjtalk.com/members?username={}', 'specified member cannot be found', 'OurDJTalk', 3),
    ('https://outgress.com/agents/{}', 'Outgress - Error', 'Outgress', 3),
    ('https://forums.pcgamer.com/members/?username={}', 'specified member cannot be found', 'PCGamer Forums', 3),
    ('https://www.plurk.com/{}', 'User Not Found!', 'Plurk', 3),
    ('https://www.realmeye.com/player/{}', 'Sorry, but we either:', 'Realmeye', 3),
    ('https://www.reverbnation.com/{}', "Sorry, we couldn't find that page", 'ReverbNation', 3),
    ('https://www.smule.com/{}', 'Page Not Found (404)', 'Smule', 3),
    ('https://soylentnews.org/~{}', 'user you requested does not exist', 'SoylentNews', 3),
    ('https://spacehey.com/{}', 'Not Found (Error 404)', 'SpaceHey', 3),
    ('https://status.cafe/users/{}', 'Page Not Found', 'Status Cafe', 3),
    ('https://trovo.live/s/{}/', 'Uh Ohhh...', 'Trovo', 3),
    ('https://data.typeracer.com/pit/profile?user={}', 'Profile Not Found', 'Typeracer', 3),
    ('https://valorantforums.com/u/{}', 'page you requested could not be found', 'Valorant Forums', 3),
    ('http://www.wikidot.com/user:info/{}', 'User does not exist', 'Wikidot', 3),
    ('https://www.wordnik.com/users/{}', 'Page Not Found', 'Wordnik', 3),
    ('https://www.furaffinity.net/user/{}', 'This user cannot be found', 'Fur Affinity', 3),
    ('https://www.interpals.net/{}', 'requested user does not exist or is inactive', 'InterPals', 3),
    ('https://www.opennet.ru/~{}', 'Имя участника не найдено', 'OpenNet', 3),
    ('https://www.avizo.cz/{}/', 'page not found', 'Avizo', 3),
    ('https://{}.booth.pm/', 'page not found', 'BOOTH', 3),
    ('https://www.bazar.cz/{}/', 'page not found', 'Bazar.cz', 3),
    ('https://{}.carbonmade.com', 'page not found', 'Carbonmade', 3),
    ('https://www.codechef.com/users/{}', 'page not found', 'CodeChef', 3),
    ('https://{}.contently.com/', 'page not found', 'Contently', 3),
    ('https://www.cracked.com/members/{}/', 'page not found', 'Cracked', 3),
    ('https://cryptohack.org/user/{}/', 'page not found', 'CryptoHack', 3),
    ('https://www.fanpop.com/fans/{}', 'page not found', 'Fanpop', 3),
    ('https://www.lesswrong.com/users/{}', 'page not found', 'LessWrong', 3),
    ('https://polymart.org/user/{}', 'page not found', 'Polymart', 3),
    ('https://profiles.wordpress.org/{}/', 'page not found', 'WordPress.org Profiles', 3),
    ('https://devrant.com/users/{}', 'page not found', 'devRant', 3),
    ('https://2Dimensions.com/a/{}', 'not found', '2Dimensions', 2),
    ('https://www.7cups.com/@{}', 'not found', '7 Cups', 2),
    ('https://www.9gag.com/u/{}', 'not found', '9GAG', 2),
    ('https://independent.academia.edu/{}', 'not found', 'Academia.edu', 2),
    ('https://airbit.com/{}', 'not found', 'Airbit', 2),
    ('https://www.airliners.net/user/{}/profile/photos', 'not found', 'Airliners', 2),
    ('https://developer.apple.com/forums/profile/{}', 'not found', 'Apple Developer', 2),
    ('https://asciinema.org/~{}', 'not found', 'Asciinema', 2),
    ('https://atcoder.jp/users/{}', 'not found', 'AtCoder', 2),
    ('https://VJudge.net/user/{}', 'not found', 'VJudge', 2),
    ('https://audiojungle.net/user/{}', 'not found', 'AudioJungle', 2),
    ('https://www.autofrage.net/nutzer/{}', 'not found', 'Autofrage', 2),
    ('https://bezuzyteczna.pl/uzytkownicy/{}', 'not found', 'Bezuzyteczna', 2),
    ('https://www.biggerpockets.com/users/{}', 'not found', 'BiggerPockets', 2),
    ('https://www.blipfoto.com/{}', 'not found', 'Blipfoto', 2),
    ('https://{}.blogspot.com', 'not found', 'Blogger', 2),
    ('https://www.bookcrossing.com/mybookshelf/{}/', 'not found', 'BookCrossing', 2),
    ('https://buzzfeed.com/{}', 'not found', 'BuzzFeed', 2),
    ('https://www.cgtrader.com/{}', 'not found', 'CGTrader', 2),
    ('https://www.cnet.com/profiles/{}/', 'not found', 'CNET', 2),
    ('https://cssbattle.dev/player/{}', 'not found', 'CSSBattle', 2),
    ('https://ctan.org/author/{}', 'not found', 'CTAN', 2),
    ('https://www.championat.com/user/{}', 'not found', 'Championat', 2),
    ('https://clapperapp.com/{}', 'not found', 'Clapper', 2),
    ('https://www.clubhouse.com/@{}', 'not found', 'Clubhouse', 2),
    ('https://coderwall.com/{}', 'not found', 'Coderwall', 2),
    ('https://coinvote.cc/profile/{}', 'not found', 'Coinvote', 2),
    ('https://www.colourlovers.com/lover/{}', 'not found', 'ColourLovers', 2),
    ('https://www.coroflot.com/{}', 'not found', 'Coroflot', 2),
    ('https://www.credly.com/users/{}', 'not found', 'Credly', 2),
    ('https://{}.crevado.com', 'not found', 'Crevado', 2),
    ('https://crowdin.com/profile/{}', 'not found', 'Crowdin', 2),
    ('https://cyberdefenders.org/p/{}', 'not found', 'CyberDefenders', 2),
    ('https://gallog.dcinside.com/{}', 'not found', 'DCInside', 2),
    ('https://{}.exposure.co/', 'not found', 'Exposure', 2),
    ('https://www.exophase.com/user/{}/', 'not found', 'Exophase', 2),
    ('https://www.eyeem.com/u/{}', 'not found', 'EyeEm', 2),
    ('https://f3.cool/{}/', 'not found', 'F3.cool', 2),
    ('https://fameswap.com/user/{}', 'not found', 'Fameswap', 2),
    ('https://www.finanzfrage.net/nutzer/{}', 'not found', 'Finanzfrage', 2),
    ('https://my.flightradar24.com/{}', 'not found', 'Flightradar24', 2),
    ('https://fortnitetracker.com/profile/all/{}', 'not found', 'FortniteTracker', 2),
    ('https://freesound.org/people/{}/', 'not found', 'Freesound', 2),
    ('https://www.gamespot.com/profile/{}/', 'not found', 'GameSpot', 2),
    ('https://gamefaqs.gamespot.com/community/{}', 'not found', 'GameFAQs', 2),
    ('https://www.gesundheitsfrage.net/nutzer/{}', 'not found', 'Gesundheitsfrage', 2),
    ('https://www.getmyuni.com/user/{}', 'not found', 'GetMyUni', 2),
    ('https://www.giantbomb.com/profile/{}/', 'not found', 'Giant Bomb', 2),
    ('https://{}.gitbook.io/', 'not found', 'GitBook', 2),
    ('https://gitee.com/{}', 'not found', 'Gitee', 2),
    ('https://www.goodreads.com/{}', 'not found', 'Goodreads', 2),
    ('https://plugins.gradle.org/u/{}', 'not found', 'Gradle Plugins', 2),
    ('https://www.gutefrage.net/nutzer/{}', 'not found', 'Gutefrage', 2),
    ('https://hackaday.io/{}', 'not found', 'Hackaday', 2),
    ('https://hackerearth.com/@{}', 'not found', 'HackerEarth', 2),
    ('https://hackmd.io/@{}', 'not found', 'HackMD', 2),
    ('https://scholar.harvard.edu/{}', 'not found', 'Harvard Scholar', 2),
    ('https://hashnode.com/@{}', 'not found', 'Hashnode', 2),
    ('https://www.ifttt.com/p/{}', 'not found', 'IFTTT', 2),
    ('https://ifunny.co/user/{}', 'not found', 'iFunny', 2),
    ('https://imgup.cz/{}', 'not found', 'ImgUp.cz', 2),
    ('https://www.imood.com/users/{}', 'not found', 'imood', 2),
    ('https://www.instapaper.com/p/{}', 'not found', 'Instapaper', 2),
    ('https://translate.jellyfin.org/user/{}/', 'not found', 'Jellyfin Weblate', 2),
    ('https://{}.jimdosite.com', 'not found', 'Jimdo', 2),
    ('https://www.kongregate.com/accounts/{}', 'not found', 'Kongregate', 2),
    ('https://www.linux.org.ru/people/{}/profile', 'not found', 'Linux.org.ru', 2),
    ('https://laracasts.com/@{}', 'not found', 'Laracasts', 2),
    ('https://linuxfr.org/users/{}', 'not found', 'LinuxFR', 2),
    ('https://lottiefiles.com/{}', 'not found', 'LottieFiles', 2),
    ('https://forums.mmorpg.com/profile/{}', 'not found', 'MMORPG Forum', 2),
    ('https://www.memrise.com/user/{}/', 'not found', 'Memrise', 2),
    ('https://musescore.com/{}', 'not found', 'MuseScore', 2),
    ('https://www.myminifactory.com/users/{}', 'not found', 'MyMiniFactory', 2),
    ('https://myspace.com/{}', 'not found', 'Myspace', 2),
    ('https://blog.naver.com/{}', 'not found', 'Naver Blog', 2),
    ('https://www.needrom.com/author/{}/', 'not found', 'Needrom', 2),
    ('https://www.nintendolife.com/users/{}', 'not found', 'Nintendo Life', 2),
    ('https://opencollective.com/{}', 'not found', 'Open Collective', 2),
    ('https://opengameart.org/users/{}', 'not found', 'OpenGameArt', 2),
    ('https://www.openstreetmap.org/user/{}', 'not found', 'OpenStreetMap', 2),
    ('https://opensource.com/users/{}', 'not found', 'Opensource.com', 2),
    ('https://pentesterlab.com/profile/{}', 'not found', 'PentesterLab', 2),
    ('https://www.hotukdeals.com/profile/{}', 'not found', 'HotUKdeals', 2),
    ('https://www.mydealz.de/profile/{}', 'not found', 'Mydealz', 2),
    ('https://www.chollometro.com/profile/{}', 'not found', 'Chollometro', 2),
    ('https://nl.pepper.com/profile/{}', 'not found', 'Pepper NL', 2),
    ('https://www.pepper.pl/profile/{}', 'not found', 'Pepper PL', 2),
    ('https://www.pinkbike.com/u/{}/', 'not found', 'Pinkbike', 2),
    ('https://pixelfed.social/{}/', 'not found', 'Pixelfed', 2),
    ('https://playstrategy.org/@/{}', 'not found', 'PlayStrategy', 2),
    ('https://pokemonshowdown.com/users/{}', 'not found', 'Pokemon Showdown', 2),
    ('http://promodj.com/{}', 'not found', 'PromoDJ', 2),
    ('https://pronouns.page/@{}', 'not found', 'Pronouns.page', 2),
    ('https://{}.rajce.idnes.cz/', 'not found', 'Rajce.net', 2),
    ('https://rateyourmusic.com/~{}', 'not found', 'Rate Your Music', 2),
    ('https://www.redbubble.com/people/{}', 'not found', 'Redbubble', 2),
    ('https://www.reisefrage.net/nutzer/{}', 'not found', 'Reisefrage', 2),
    ('https://www.roblox.com/user.aspx?username={}', 'not found', 'Roblox', 2),
    ('https://swapd.co/u/{}', 'not found', 'SWAPD', 2),
    ('https://www.sbazar.cz/{}', 'not found', 'Sbazar.cz', 2),
    ('https://seoforum.com/@{}', 'not found', 'SEOForum', 2),
    ('https://www.shelf.im/{}', 'not found', 'Shelf', 2),
    ('https://www.shitpostbot.com/user/{}', 'not found', 'ShitpostBot 5000', 2),
    ('https://{}.slack.com', 'not found', 'Slack', 2),
    ('https://www.slant.co/users/{}', 'not found', 'Slant', 2),
    ('https://{}.smugmug.com', 'not found', 'SmugMug', 2),
    ('https://www.snapchat.com/add/{}', 'not found', 'Snapchat', 2),
    ('https://www.xvideos.com/profiles/{}', 'not found', 'Xvideos', 2),
    ('https://pornhub.com/users/{}', 'not found', 'Pornhub', 2),
    ('https://xhamster.com/users/{}', 'not found', 'xHamster', 2),
    ('https://www.linkedin.com/in/{}', 'not found', 'LinkedIn', 2),
    ('https://open.spotify.com/user/{}', 'not found', 'Spotify', 2),
    ('https://t.me/{}', '<title>Telegram Messenger</title>', 'Telegram', 2),
]


# ---------------------------------------------------------------------------
# Checking
# ---------------------------------------------------------------------------
def check_site(url, not_found_text, username, site_name, needed):
    """Run the 3 checks. Returns (result, printable_line); result is True, False or None."""
    link = url.format(username)
    try:
        r = requests.get(link, headers=HEADERS, timeout=TIMEOUT)
    except Exception as e:  # network errors, timeouts, browser CORS blocks
        msg = str(e).splitlines()[0][:120] if str(e) else type(e).__name__
        return None, f"[{YELLOW}{WARNING}{RESET}] Could not check {PURPLE}{site_name}{RESET}: {msg}"

    # A proxy can hand back the real final address in this header; otherwise use r.url.
    final_url = r.headers.get("x-final-url", r.url)

    votes = []
    votes.append(r.status_code == 200)                           # 1. status code
    votes.append(not_found_text.lower() not in r.text.lower())   # 2. page content
    votes.append(username.lower() in final_url.lower())          # 3. final URL

    if sum(votes) >= needed:
        return True, f"[{GREEN}{PLUS}{RESET}] {username} Found at {PURPLE}{site_name}{RESET}"
    return False, f"[{RED}{MINUS}{RESET}] {username} Not found at {PURPLE}{site_name}{RESET}"


def search(user):
    def run_one(site):
        url, text, name, needed = site
        return check_site(url, text, user, name, needed)

    results = []
    if IS_WEB or WORKERS <= 1:
        # The browser has no threads, so go through the list one site at a time.
        for site in SITES:
            result, line = run_one(site)
            print(line)
            results.append(result)
    else:
        from concurrent.futures import ThreadPoolExecutor
        with ThreadPoolExecutor(max_workers=WORKERS) as pool:
            for result, line in pool.map(run_one, SITES):   # keeps list order
                print(line)
                results.append(result)

    found = sum(1 for r in results if r is True)
    failed = sum(1 for r in results if r is None)
    print(f"\n[{GREEN}{PLUS}{RESET}] {found} found, {len(results) - found - failed} not found, "
          f"{failed} could not be checked ({len(results)} sites).")


# ---------------------------------------------------------------------------
# Screen
# ---------------------------------------------------------------------------
def clear_screen():
    if IS_WEB:
        print("\x1bc", end="")           # the web terminal clears on this code
    elif uses_win:
        os.system("cls")
    else:
        os.system("clear")


def pause(seconds):
    if not IS_WEB:                        # sleeping would only freeze the browser tab
        time.sleep(seconds)


def print_banner():
    print(
        "\n\n"
        "                    ###########\n"
        "                 #################\n"
        "               ######         ######\n"
        "             ######  ####       ######\n"
        "            ###### ##            ######\n"
        "            ##### ##    ###       #####\n"
        "           #####       #####       #####\n"
        "           #####       #####       #####\n"
        "           #####        ###        #####\n"
        "            #####       ###       #####\n"
        "            ######     #####     ######\n"
        "             ######             ######\n"
        "               ######         ##########\n"
        "                 #################  ######\n"
        "                    ###########       ######\n"
        "                                        ######\n"
        "                                          ######\n"
        "                                          ########\n"
        "                                          ##  ##\n"
        "                                              ##\n"

        "\n"
        "       #     # #    # #       ####   ####  #    # #####  \n"
        "       #     # ##   # #      #    # #    # #   #  #    # \n"
        "       #     # # #  # #      #    # #      ####   #    # \n"
        "       #     # #  # # #      #    # #      #  #   #####  \n"
        "       #     # #   ## #      #    # #    # #   #  #   #  \n"
        "        #####  #    # ######  ####   ####  #    # #    # \n"
        "\n"
        "            ┌────────────────────────────────────┐\n"
        "            │   1)  Username Search              │\n"
        "            │   2)  Exit                         │\n"
        "            └────────────────────────────────────┘\n"
    )


# ---------------------------------------------------------------------------
# Menus
# ---------------------------------------------------------------------------
def menu_loop():
    """Shared by every platform: banner, menu, search, repeat."""
    print_banner()
    pause(1)
    print("\n\n Unlocking Tools...")
    pause(1)

    clear_screen()
    print_banner()

    while True:
        try:
            x = input("     > ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            return

        if x == "1":
            try:
                xx = input("Username > ").strip()
            except (EOFError, KeyboardInterrupt):
                print()
                return
            if not xx:
                print("Please enter a username.")
                continue
            search(xx)
            print()
        elif x == "2":
            return
        else:
            print("Invalid Input")
            pause(3)
            clear_screen()
            print_banner()


def main_win():
    # win is secondary build
    menu_loop()


def main_mac():
    print("MacOS Support Is coming Soon!")
    pause(8)
    sys.exit()


def main_linux():
    # main build
    menu_loop()


def main_web():
    # runs in the browser through Pyodide
    menu_loop()


def main():
    if IS_WEB:
        main_web()
    elif uses_win:
        main_win()
    elif uses_unix:
        main_linux()
    elif uses_mac:
        main_mac()
    else:
        print("OS Not Supported")


if __name__ == "__main__":
    main()
