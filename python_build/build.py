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
  # Build   - Python
  
  # Symbols - ├ ─ │ └  ┤ ┘ ┐ ┌
  #-----------------
  # ~/.local/share/unlockr/venv/bin/python ~/Desktop/build_/python_build/build.py
  

import random 
import os
import sys
import math
import string
import time
import platform 
import requests


os1 = platform.system()

if os1 == "Windows":
    uses_win = True
    uses_mac = False
    uses_unix = False
elif os1 == "Darwin":
    uses_win = False
    uses_mac = True
    uses_unix = False
elif os1 == "Linux":
    uses_win = False
    uses_mac = False
    uses_unix = True
else:
    print("OS is not supported.")

RESET = "\033[0m"
RED = "\033[31m"
YELLOW = "\033[33m"
GREEN = "\033[32m"
PURPLE = "\033[95m"
PLUS = "+"
MINUS = "-"
WARNING = "!"




def search(user):
    
    def check_site(url, not_found_text, username, site_name, needed):
        link = url.format(username)
        try:
            r = requests.get(link, headers={"User-Agent": "Mozilla/5.0"}, timeout=8)
        except requests.RequestException as e:
            print(f"[{YELLOW}{WARNING [0]}{RESET}] Could not check {PURPLE}{site_name}{RESET}: {e}")
            return None

        votes = []
        votes.append(r.status_code == 200)                         
        votes.append(not_found_text.lower() not in r.text.lower()) 
        votes.append(username.lower() in r.url.lower())            

        if sum(votes) >= needed:
            print(f"[{GREEN}{PLUS [0]}{RESET}] {username} Found at {PURPLE}{site_name}{RESET}")
            return True
        else:
            print(f"[{RED}{MINUS [0]}{RESET}] {username} Not found at {PURPLE}{site_name}{RESET}")
            return False

    check_site("https://github.com/", "Page not found", user, "Github", 2)
    check_site("https://gitlab.com/", "Page not found", user, "Gitlab", 2)
    check_site("https://codeberg.org/", "Not found", user, "Codeberg", 2)
    check_site("https://tiktok.com/@", "Couldn't find this account", user, "Tiktok", 2)
    check_site("https://www.youtube.com/@", "This page isn't available", user, "YouTube", 3)
    check_site("https://reddit.com/user/", "This page isn't available", user, "Reddit", 3)
    check_site("https://discord.gg/users/", "Page not found", user, "Discord", 3)
    check_site("https://quora.com/profiles/", "Oops! The page you were looking for doesn't exist.", user, "Quora", 3)
    check_site("https://pastebin.com/u/", "Not Found (#404)", user, "Pastebin", 2)
    check_site("https://instagram.com/", "this page isn't available", user, "Instagram", 3)
    check_site("https://github.com/", "isn's available", user, "Facebook", 3)
    check_site("https://x.com/", "This account doesn't exist", user, "X / Twitter", 2)
    check_site("https://xboxgamertag.com/search/", "doesn't exist", user, "Xbox", 2)
    check_site("https://psnprofiles.com/", "couldn't find a user", user, "Playstation", 2)
    check_site("https://gravatar.com/{}", "not found", user, "Gravatar", 3)
    check_site("https://about.me/{}", "not found", user, "About.me", 3)
    check_site("https://linktr.ee/{}", "doesn't exist", user, "Linktree", 3)
    check_site("https://ko-fi.com/{}", "page not found", user, "Ko-fi", 3)
    check_site("https://www.buymeacoffee.com/{}", "not found", user, "BuyMeACoffee", 3)
    check_site("https://venmo.com/u/{}", "not found", user, "Venmo", 3)
    check_site("https://paypal.me/{}", "not found", user, "PayPal.me", 3)
    check_site("https://www.etsy.com/shop/{}", "not found", user, "Etsy", 3)
    check_site("https://www.ebay.com/usr/{}", "not found", user, "eBay", 3)
    check_site("https://www.fiverr.com/{}", "not found", user, "Fiverr", 3)
    check_site("https://gist.github.com/{}", "not found", user, "GitHub Gist", 3)
    check_site("https://hackerone.com/{}", "page not found", user, "HackerOne", 3)
    check_site("https://bugcrowd.com/{}", "not found", user, "Bugcrowd", 3)
    check_site("https://tryhackme.com/p/{}", "not found", user, "TryHackMe", 3)
    check_site("https://leetcode.com/{}", "page not found", user, "LeetCode", 3)
    check_site("https://www.codecademy.com/profiles/{}", "not found", user, "Codecademy", 3)
    check_site("https://codepen.io/{}", "not found", user, "CodePen", 3)
    check_site("https://jsfiddle.net/user/{}", "not found", user, "JSFiddle", 3)
    check_site("https://codeforces.com/profile/{}", "not found", user, "Codeforces", 3)
    check_site("https://www.hackerrank.com/{}", "not found", user, "HackerRank", 3)
    check_site("https://scratch.mit.edu/users/{}", "not found", user, "Scratch", 3)
    check_site("https://namemc.com/profile/{}", "not found", user, "NameMC", 3)
    check_site("https://lichess.org/@/{}", "page not found", user, "Lichess", 3)
    check_site("https://www.chess.com/member/{}", "not found", user, "Chess.com", 3)
    check_site("https://www.last.fm/user/{}", "not found", user, "Last.fm", 3)
    check_site("https://{}.bandcamp.com", "not found", user, "Bandcamp", 3)
    check_site("https://www.mixcloud.com/{}", "not found", user, "Mixcloud", 3)
    check_site("https://genius.com/{}", "not found", user, "Genius", 3)
    check_site("https://letterboxd.com/{}", "not found", user, "Letterboxd", 3)
    check_site("https://myanimelist.net/profile/{}", "404 not found", user, "MyAnimeList", 3)
    check_site("https://anilist.co/user/{}", "not found", user, "AniList", 3)   
    check_site("https://kitsu.io/users/{}", "not found", user, "Kitsu", 3)
    check_site("https://www.wattpad.com/user/{}", "not found", user, "Wattpad", 3)
    check_site("https://archiveofourown.org/users/{}", "error 404", user, "AO3", 3)
    check_site("https://{}.substack.com", "not found", user, "Substack", 3)
    check_site("https://disqus.com/by/{}", "not found", user, "Disqus", 3)
    check_site("https://{}.gumroad.com", "not found", user, "Gumroad", 3)
    check_site("https://www.producthunt.com/@{}", "not found", user, "Product Hunt", 3)
    check_site("https://wellfound.com/u/{}", "not found", user, "Wellfound", 3)
    check_site("https://www.slideshare.net/{}", "not found", user, "SlideShare", 3)
    check_site("https://www.scribd.com/{}", "not found", user, "Scribd", 3)
    check_site("https://issuu.com/{}", "not found", user, "Issuu", 3)
    check_site("https://calendly.com/{}", "not found", user, "Calendly", 3)
    check_site("https://trello.com/{}", "not found", user, "Trello", 3)
    check_site("https://hub.docker.com/u/{}", "not found", user, "Docker Hub", 3)
    check_site("https://pypi.org/user/{}", "page not found", user, "PyPI", 3)
    check_site("https://rubygems.org/profiles/{}", "not found", user, "RubyGems", 3)
    check_site("https://packagist.org/users/{}/", "not found", user, "Packagist", 3)
    check_site("https://huggingface.co/{}", "404", user, "Hugging Face", 3)
    check_site("https://launchpad.net/~{}", "not found", user, "Launchpad", 3)
    check_site("https://sourceforge.net/u/{}", "not found", user, "SourceForge", 3)
    check_site("https://gitea.com/{}", "not found", user, "Gitea", 3)
    check_site("https://git.sr.ht/~{}", "not found", user, "SourceHut", 3)
    check_site("https://en.wikipedia.org/wiki/User:{}", "is not registered", user, "Wikipedia", 3)
    check_site("https://commons.wikimedia.org/wiki/User:{}", "is not registered", user, "Wikimedia Commons", 3)
    check_site("https://www.fandom.com/wiki/User:{}", "not found", user, "Fandom", 3)
    check_site("https://vk.com/{}", "not found", user, "VK", 3)
    check_site("https://{}.livejournal.com", "not found", user, "LiveJournal", 3)
    check_site("https://www.dailymotion.com/{}", "not found", user, "Dailymotion", 3)
    check_site("https://rumble.com/user/{}", "not found", user, "Rumble", 3)
    check_site("https://odysee.com/@{}", "not found", user, "Odysee", 3)
    check_site("https://www.bitchute.com/channel/{}", "not found", user, "BitChute", 3)
    check_site("https://kick.com/{}", "not found", user, "Kick", 3)
    check_site("https://www.speedrun.com/users/{}", "not found", user, "Speedrun.com", 3)
    check_site("https://osu.ppy.sh/users/{}", "not found", user, "osu!", 3)
    check_site("https://{}.itch.io", "not found", user, "itch.io", 3)
    check_site("https://gamejolt.com/@{}", "not found", user, "Game Jolt", 3)
    check_site("https://{}.newgrounds.com", "not found", user, "Newgrounds", 3)
    check_site("https://www.duolingo.com/profile/{}", "not found", user, "Duolingo", 3)
    check_site("https://www.myfitnesspal.com/profile/{}", "not found", user, "MyFitnessPal", 3)
    check_site("https://untappd.com/user/{}", "not found", user, "Untappd", 3)
    check_site("https://www.tripadvisor.com/members/{}", "not found", user, "TripAdvisor", 3)
    check_site("https://foursquare.com/{}", "not found", user, "Foursquare", 3)
    check_site("https://www.houzz.com/user/{}", "not found", user, "Houzz", 3)
    check_site("https://vsco.co/{}", "not found", user, "VSCO", 3)
    check_site("https://500px.com/p/{}", "not found", user, "500px", 3)
    check_site("https://unsplash.com/@{}", "not found", user, "Unsplash", 3)
    check_site("https://www.pexels.com/@{}", "not found", user, "Pexels", 3)
    check_site("https://giphy.com/{}", "not found", user, "Giphy", 3)
    check_site("https://www.figma.com/@{}", "not found", user, "Figma", 3)
    check_site("https://{}.carrd.co", "not found", user, "Carrd", 3)
    check_site("https://gab.com/{}", "not found", user, "Gab", 3)
    check_site("https://www.minds.com/{}", "not found", user, "Minds", 3)
    check_site("https://flipboard.com/@{}", "not found", user, "Flipboard", 3)
    check_site("https://hubpages.com/@{}", "not found", user, "HubPages", 3)
    check_site("https://www.instructables.com/member/{}", "not found", user, "Instructables", 3)
    check_site("https://www.thingiverse.com/{}", "not found", user, "Thingiverse", 3)
    check_site("https://sketchfab.com/{}", "not found", user, "Sketchfab", 3)
    check_site("https://www.artstation.com/{}", "not found", user, "ArtStation", 3)
    check_site("https://www.ravelry.com/people/{}", "not found", user, "Ravelry", 3)
    check_site("https://www.codewars.com/users/{}", "not found", user, "Codewars", 3)
    check_site("https://exercism.org/profiles/{}", "not found", user, "Exercism", 3)
    check_site("https://www.freecodecamp.org/{}", "not found", user, "freeCodeCamp", 3)
    check_site("https://glitch.com/@{}", "not found", user, "Glitch", 3)
    check_site("https://observablehq.com/@{}", "not found", user, "Observable", 3)
    check_site("https://lobste.rs/u/{}", "not found", user, "Lobsters", 3)
    check_site("https://slashdot.org/~{}", "not found", user, "Slashdot", 3)
    check_site("https://www.metacritic.com/user/{}", "not found", user, "Metacritic", 3)
    check_site("https://www.discogs.com/user/{}", "not found", user, "Discogs", 3)
    check_site("https://audiomack.com/{}", "not found", user, "Audiomack", 3)
    check_site("https://forum.arduino.cc/u/{}/summary", "exist or is private", user, "Arduino Forum", 3)
    check_site("https://ask.fedoraproject.org/u/{}", "exist or is private", user, "Ask Fedora", 3)
    check_site("https://forum.dangerousthings.com/u/{}", "exist or is private", user, "BioHacking Forum", 3)
    check_site("https://community.bitwarden.com/u/{}/summary", "exist or is private", user, "Bitwarden Forum", 3)
    check_site("https://community.brave.com/u/{}/", "exist or is private", user, "Brave Community", 3)
    check_site("https://forum.cfx.re/u/{}/summary", "exist or is private", user, "Cfx.re Forum", 3)
    check_site("https://caddy.community/u/{}/summary", "exist or is private", user, "Caddy Community", 3)
    check_site("https://community.cartalk.com/u/{}/summary", "exist or is private", user, "Car Talk Community", 3)
    check_site("https://choice.community/u/{}/summary", "exist or is private", user, "Choice Community", 3)
    check_site("https://community.cloudflare.com/u/{}", "exist or is private", user, "Cloudflare Community", 3)
    check_site("https://community.cryptomator.org/u/{}", "exist or is private", user, "Cryptomator Forum", 3)
    check_site("https://discuss.elastic.co/u/{}", "exist or is private", user, "Elastic Discuss", 3)
    check_site("https://forums.envato.com/u/{}", "exist or is private", user, "Envato Forum", 3)
    check_site("https://forum.hackthebox.com/u/{}", "exist or is private", user, "HackTheBox Forum", 3)
    check_site("https://forum.hackersploit.org/u/{}", "exist or is private", user, "HackerSploit Forum", 3)
    check_site("https://community.icons8.com/u/{}/summary", "exist or is private", user, "Icons8 Community", 3)
    check_site("https://forum.ionicframework.com/u/{}", "exist or is private", user, "Ionic Forum", 3)
    check_site("https://discourse.joplinapp.org/u/{}", "exist or is private", user, "Joplin Forum", 3)
    check_site("https://discourse.jupyter.org/u/{}/summary", "exist or is private", user, "Jupyter Forum", 3)
    check_site("https://forum.leasehackr.com/u/{}/summary/", "exist or is private", user, "Leasehackr", 3)
    check_site("https://community.n8n.io/u/{}/summary", "exist or is private", user, "n8n Community", 3)
    check_site("https://help.nextcloud.com/u/{}/summary", "exist or is private", user, "Nextcloud Forum", 3)
    check_site("https://nothing.community/u/{}", "exist or is private", user, "Nothing Community", 3)
    check_site("https://discuss.python.org/u/{}/summary", "exist or is private", user, "Python.org Discussions", 3)
    check_site("https://forum.rclone.org/u/{}", "exist or is private", user, "Rclone Forum", 3)
    check_site("https://ruby-forum.com/u/{}/summary", "exist or is private", user, "Ruby Forums", 3)
    check_site("https://community.signalusers.org/u/{}", "exist or is private", user, "Signal Community", 3)
    check_site("https://forum.spells8.com/u/{}", "exist or is private", user, "Spells8 Forum", 3)
    check_site("https://forum.sublimetext.com/u/{}", "exist or is private", user, "Sublime Forum", 3)
    check_site("https://discourse.wicg.io/u/{}/summary", "exist or is private", user, "WICG Forum", 3)
    check_site("https://chaos.social/@{}", "page you are looking for isn't here", user, "Chaos Social", 3)
    check_site("https://fosstodon.org/@{}", "page you are looking for isn't here", user, "Fosstodon", 3)
    check_site("https://framapiaf.org/@{}", "page you are looking for isn't here", user, "Framapiaf", 3)
    check_site("https://mamot.fr/@{}", "page you are looking for isn't here", user, "Mamot", 3)
    check_site("https://mastodon.cloud/@{}", "page you are looking for isn't here", user, "mastodon.cloud", 3)
    check_site("https://mastodon.social/@{}", "page you are looking for isn't here", user, "mastodon.social", 3)
    check_site("https://mastodon.xyz/@{}", "page you are looking for isn't here", user, "mastodon.xyz", 3)
    check_site("https://mstdn.social/@{}", "page you are looking for isn't here", user, "mstdn.social", 3)
    check_site("https://mstdn.io/@{}", "page you are looking for isn't here", user, "mstdn.io", 3)
    check_site("https://allmylinks.com/{}", "Page not found", user, "AllMyLinks", 3)
    check_site("https://aniworld.to/user/profil/{}", "Dieses Profil ist nicht verfügbar", user, "AniWorld", 3)
    check_site("https://discussions.apple.com/profile/{}", "Looking for something in Apple Support Communities?", user, "Apple Discussions", 3)
    check_site("https://blitztactics.com/{}", "That page doesn't exist", user, "Blitz Tactics", 3)
    check_site("https://career.habr.com/{}", "Ошибка 404", user, "Career.habr", 3)
    check_site("https://profil.chatujme.cz/{}", "Neexistující profil", user, "Chatujme.cz", 3)
    check_site("https://www.clozemaster.com/players/{}", "Player not found", user, "Clozemaster", 3)
    check_site("https://profile.codersrank.io/user/{}/", "not a registered member", user, "Coders Rank", 3)
    check_site("https://codolio.com/profile/{}", "Page Not Found | Codolio", user, "Codolio", 3)
    check_site("https://cplusplus.com/user/{}", "404 Page Not Found", user, "Cplusplus", 3)
    check_site("https://cults3d.com/en/users/{}/creations", "this page is not working", user, "Cults3D", 3)
    check_site("https://dmoj.ca/user/{}", "No such user", user, "DMOJ", 3)
    check_site("https://www.dealabs.com/profile/{}", "La page que vous essayez", user, "Dealabs", 3)
    check_site("https://forums.digitalspy.com/profile/{}", "could not be found", user, "DigitalSpy", 3)
    check_site("https://www.gaiaonline.com/profiles/{}", "user does not exist", user, "GaiaOnline", 3)
    check_site("https://hackenproof.com/hackers/{}", "Page not found", user, "HackenProof", 3)
    check_site("https://hive.blog/@{}", "User Not Found", user, "Hive Blog", 3)
    check_site("https://hubski.com/user/{}", "No such user", user, "Hubski", 3)
    check_site("https://lemmy.world/u/{}", "<h1>Error!</h1>", user, "Lemmy.world", 3)
    check_site("https://www.mydramalist.com/profile/{}", "requested page was not found", user, "MyDramaList", 3)
    check_site("https://community.native-instruments.com/profile/{}", "could not be found", user, "NI Community Forum", 3)
    check_site("https://www.nitrotype.com/racer/{}", "Race Your Friends", user, "NitroType", 3)
    check_site("https://ourdjtalk.com/members?username={}", "specified member cannot be found", user, "OurDJTalk", 3)
    check_site("https://outgress.com/agents/{}", "Outgress - Error", user, "Outgress", 3)
    check_site("https://forums.pcgamer.com/members/?username={}", "specified member cannot be found", user, "PCGamer Forums", 3)
    check_site("https://www.plurk.com/{}", "User Not Found!", user, "Plurk", 3)
    check_site("https://www.realmeye.com/player/{}", "Sorry, but we either:", user, "Realmeye", 3)
    check_site("https://www.reverbnation.com/{}", "Sorry, we couldn't find that page", user, "ReverbNation", 3)
    check_site("https://www.smule.com/{}", "Page Not Found (404)", user, "Smule", 3)
    check_site("https://soylentnews.org/~{}", "user you requested does not exist", user, "SoylentNews", 3)
    check_site("https://spacehey.com/{}", "Not Found (Error 404)", user, "SpaceHey", 3)
    check_site("https://status.cafe/users/{}", "Page Not Found", user, "Status Cafe", 3)
    check_site("https://trovo.live/s/{}/", "Uh Ohhh...", user, "Trovo", 3)
    check_site("https://data.typeracer.com/pit/profile?user={}", "Profile Not Found", user, "Typeracer", 3)
    check_site("https://valorantforums.com/u/{}", "page you requested could not be found", user, "Valorant Forums", 3)
    check_site("http://www.wikidot.com/user:info/{}", "User does not exist", user, "Wikidot", 3)
    check_site("https://www.wordnik.com/users/{}", "Page Not Found", user, "Wordnik", 3)
    check_site("https://www.furaffinity.net/user/{}", "This user cannot be found", user, "Fur Affinity", 3)
    check_site("https://www.interpals.net/{}", "requested user does not exist or is inactive", user, "InterPals", 3)
    check_site("https://www.opennet.ru/~{}", "Имя участника не найдено", user, "OpenNet", 3)
    check_site("https://www.avizo.cz/{}/", "page not found", user, "Avizo", 3)
    check_site("https://{}.booth.pm/", "page not found", user, "BOOTH", 3)
    check_site("https://www.bazar.cz/{}/", "page not found", user, "Bazar.cz", 3)
    check_site("https://{}.carbonmade.com", "page not found", user, "Carbonmade", 3)
    check_site("https://www.codechef.com/users/{}", "page not found", user, "CodeChef", 3)
    check_site("https://{}.contently.com/", "page not found", user, "Contently", 3)
    check_site("https://www.cracked.com/members/{}/", "page not found", user, "Cracked", 3)
    check_site("https://cryptohack.org/user/{}/", "page not found", user, "CryptoHack", 3)
    check_site("https://www.fanpop.com/fans/{}", "page not found", user, "Fanpop", 3)
    check_site("https://www.lesswrong.com/users/{}", "page not found", user, "LessWrong", 3)
    check_site("https://polymart.org/user/{}", "page not found", user, "Polymart", 3)
    check_site("https://profiles.wordpress.org/{}/", "page not found", user, "WordPress.org Profiles", 3)
    check_site("https://devrant.com/users/{}", "page not found", user, "devRant", 3)
    check_site("https://2Dimensions.com/a/{}", "not found", user, "2Dimensions", 2)
    check_site("https://www.7cups.com/@{}", "not found", user, "7 Cups", 2)
    check_site("https://www.9gag.com/u/{}", "not found", user, "9GAG", 2)
    check_site("https://independent.academia.edu/{}", "not found", user, "Academia.edu", 2)
    check_site("https://airbit.com/{}", "not found", user, "Airbit", 2)
    check_site("https://www.airliners.net/user/{}/profile/photos", "not found", user, "Airliners", 2)
    check_site("https://developer.apple.com/forums/profile/{}", "not found", user, "Apple Developer", 2)
    check_site("https://asciinema.org/~{}", "not found", user, "Asciinema", 2)
    check_site("https://atcoder.jp/users/{}", "not found", user, "AtCoder", 2)
    check_site("https://VJudge.net/user/{}", "not found", user, "VJudge", 2)
    check_site("https://audiojungle.net/user/{}", "not found", user, "AudioJungle", 2)
    check_site("https://www.autofrage.net/nutzer/{}", "not found", user, "Autofrage", 2)
    check_site("https://bezuzyteczna.pl/uzytkownicy/{}", "not found", user, "Bezuzyteczna", 2)
    check_site("https://www.biggerpockets.com/users/{}", "not found", user, "BiggerPockets", 2)
    check_site("https://www.blipfoto.com/{}", "not found", user, "Blipfoto", 2)
    check_site("https://{}.blogspot.com", "not found", user, "Blogger", 2)
    check_site("https://www.bookcrossing.com/mybookshelf/{}/", "not found", user, "BookCrossing", 2)
    check_site("https://buzzfeed.com/{}", "not found", user, "BuzzFeed", 2)
    check_site("https://www.cgtrader.com/{}", "not found", user, "CGTrader", 2)
    check_site("https://www.cnet.com/profiles/{}/", "not found", user, "CNET", 2)
    check_site("https://cssbattle.dev/player/{}", "not found", user, "CSSBattle", 2)
    check_site("https://ctan.org/author/{}", "not found", user, "CTAN", 2)
    check_site("https://www.championat.com/user/{}", "not found", user, "Championat", 2)
    check_site("https://clapperapp.com/{}", "not found", user, "Clapper", 2)
    check_site("https://www.clubhouse.com/@{}", "not found", user, "Clubhouse", 2)
    check_site("https://coderwall.com/{}", "not found", user, "Coderwall", 2)
    check_site("https://coinvote.cc/profile/{}", "not found", user, "Coinvote", 2)
    check_site("https://www.colourlovers.com/lover/{}", "not found", user, "ColourLovers", 2)
    check_site("https://www.coroflot.com/{}", "not found", user, "Coroflot", 2)
    check_site("https://www.credly.com/users/{}", "not found", user, "Credly", 2)
    check_site("https://{}.crevado.com", "not found", user, "Crevado", 2)
    check_site("https://crowdin.com/profile/{}", "not found", user, "Crowdin", 2)
    check_site("https://cyberdefenders.org/p/{}", "not found", user, "CyberDefenders", 2)
    check_site("https://gallog.dcinside.com/{}", "not found", user, "DCInside", 2)
    check_site("https://{}.exposure.co/", "not found", user, "Exposure", 2)
    check_site("https://www.exophase.com/user/{}/", "not found", user, "Exophase", 2)
    check_site("https://www.eyeem.com/u/{}", "not found", user, "EyeEm", 2)
    check_site("https://f3.cool/{}/", "not found", user, "F3.cool", 2)
    check_site("https://fameswap.com/user/{}", "not found", user, "Fameswap", 2)
    check_site("https://www.finanzfrage.net/nutzer/{}", "not found", user, "Finanzfrage", 2)
    check_site("https://my.flightradar24.com/{}", "not found", user, "Flightradar24", 2)
    check_site("https://fortnitetracker.com/profile/all/{}", "not found", user, "FortniteTracker", 2)
    check_site("https://freesound.org/people/{}/", "not found", user, "Freesound", 2)
    check_site("https://www.gamespot.com/profile/{}/", "not found", user, "GameSpot", 2)
    check_site("https://gamefaqs.gamespot.com/community/{}", "not found", user, "GameFAQs", 2)
    check_site("https://www.gesundheitsfrage.net/nutzer/{}", "not found", user, "Gesundheitsfrage", 2)
    check_site("https://www.getmyuni.com/user/{}", "not found", user, "GetMyUni", 2)
    check_site("https://www.giantbomb.com/profile/{}/", "not found", user, "Giant Bomb", 2)
    check_site("https://{}.gitbook.io/", "not found", user, "GitBook", 2)
    check_site("https://gitee.com/{}", "not found", user, "Gitee", 2)
    check_site("https://www.goodreads.com/{}", "not found", user, "Goodreads", 2)
    check_site("https://plugins.gradle.org/u/{}", "not found", user, "Gradle Plugins", 2)
    check_site("https://www.gutefrage.net/nutzer/{}", "not found", user, "Gutefrage", 2)
    check_site("https://hackaday.io/{}", "not found", user, "Hackaday", 2)
    check_site("https://hackerearth.com/@{}", "not found", user, "HackerEarth", 2)
    check_site("https://hackmd.io/@{}", "not found", user, "HackMD", 2)
    check_site("https://scholar.harvard.edu/{}", "not found", user, "Harvard Scholar", 2)
    check_site("https://hashnode.com/@{}", "not found", user, "Hashnode", 2)
    check_site("https://www.ifttt.com/p/{}", "not found", user, "IFTTT", 2)
    check_site("https://ifunny.co/user/{}", "not found", user, "iFunny", 2)
    check_site("https://imgup.cz/{}", "not found", user, "ImgUp.cz", 2)
    check_site("https://www.imood.com/users/{}", "not found", user, "imood", 2)
    check_site("https://www.instapaper.com/p/{}", "not found", user, "Instapaper", 2)
    check_site("https://translate.jellyfin.org/user/{}/", "not found", user, "Jellyfin Weblate", 2)
    check_site("https://{}.jimdosite.com", "not found", user, "Jimdo", 2)
    check_site("https://www.kongregate.com/accounts/{}", "not found", user, "Kongregate", 2)
    check_site("https://www.linux.org.ru/people/{}/profile", "not found", user, "Linux.org.ru", 2)
    check_site("https://laracasts.com/@{}", "not found", user, "Laracasts", 2)
    check_site("https://linuxfr.org/users/{}", "not found", user, "LinuxFR", 2)
    check_site("https://lottiefiles.com/{}", "not found", user, "LottieFiles", 2)
    check_site("https://forums.mmorpg.com/profile/{}", "not found", user, "MMORPG Forum", 2)
    check_site("https://www.memrise.com/user/{}/", "not found", user, "Memrise", 2)
    check_site("https://musescore.com/{}", "not found", user, "MuseScore", 2)
    check_site("https://www.myminifactory.com/users/{}", "not found", user, "MyMiniFactory", 2)
    check_site("https://myspace.com/{}", "not found", user, "Myspace", 2)
    check_site("https://blog.naver.com/{}", "not found", user, "Naver Blog", 2)
    check_site("https://www.needrom.com/author/{}/", "not found", user, "Needrom", 2)
    check_site("https://www.nintendolife.com/users/{}", "not found", user, "Nintendo Life", 2)
    check_site("https://opencollective.com/{}", "not found", user, "Open Collective", 2)
    check_site("https://opengameart.org/users/{}", "not found", user, "OpenGameArt", 2)
    check_site("https://www.openstreetmap.org/user/{}", "not found", user, "OpenStreetMap", 2)
    check_site("https://opensource.com/users/{}", "not found", user, "Opensource.com", 2)
    check_site("https://pentesterlab.com/profile/{}", "not found", user, "PentesterLab", 2)
    check_site("https://www.hotukdeals.com/profile/{}", "not found", user, "HotUKdeals", 2)
    check_site("https://www.mydealz.de/profile/{}", "not found", user, "Mydealz", 2)
    check_site("https://www.chollometro.com/profile/{}", "not found", user, "Chollometro", 2)
    check_site("https://nl.pepper.com/profile/{}", "not found", user, "Pepper NL", 2)
    check_site("https://www.pepper.pl/profile/{}", "not found", user, "Pepper PL", 2)
    check_site("https://www.pinkbike.com/u/{}/", "not found", user, "Pinkbike", 2)
    check_site("https://pixelfed.social/{}/", "not found", user, "Pixelfed", 2)
    check_site("https://playstrategy.org/@/{}", "not found", user, "PlayStrategy", 2)
    check_site("https://pokemonshowdown.com/users/{}", "not found", user, "Pokemon Showdown", 2)
    check_site("http://promodj.com/{}", "not found", user, "PromoDJ", 2)
    check_site("https://pronouns.page/@{}", "not found", user, "Pronouns.page", 2)
    check_site("https://{}.rajce.idnes.cz/", "not found", user, "Rajce.net", 2)
    check_site("https://rateyourmusic.com/~{}", "not found", user, "Rate Your Music", 2)
    check_site("https://www.redbubble.com/people/{}", "not found", user, "Redbubble", 2)
    check_site("https://www.reisefrage.net/nutzer/{}", "not found", user, "Reisefrage", 2)
    check_site("https://www.roblox.com/user.aspx?username={}", "not found", user, "Roblox", 2)
    check_site("https://swapd.co/u/{}", "not found", user, "SWAPD", 2)
    check_site("https://www.sbazar.cz/{}", "not found", user, "Sbazar.cz", 2)
    check_site("https://seoforum.com/@{}", "not found", user, "SEOForum", 2)
    check_site("https://www.shelf.im/{}", "not found", user, "Shelf", 2)
    check_site("https://www.shitpostbot.com/user/{}", "not found", user, "ShitpostBot 5000", 2)
    check_site("https://{}.slack.com", "not found", user, "Slack", 2)
    check_site("https://www.slant.co/users/{}", "not found", user, "Slant", 2)
    check_site("https://{}.smugmug.com", "not found", user, "SmugMug", 2)
    check_site("https://www.snapchat.com/add/{}", "not found", user, "Snapchat", 2)
    check_site("https:/xvideos.com/profiles/{}", "not found", user, "Xvideos", 2)
    check_site("https://pornhub.com/users/{}", "not found", user, "Pornhub", 2)
    check_site("https://xhamster.com/users/{}", "not found", user, "xHamster", 2)
    check_site("https://linkedin/in/{}", "not found", user, "LinkedIn", 2)
    check_site("https://open.spotify.com/user/{}", "not found", user, "Spotify", 2)
    check_site("https://t.me/{}", "<title>Telegram Messenger</title>", user, "Telegram", 2)

    
    

    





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
                                      

                                                   
def main_win():
    # win is secondary build
    print_banner()

    time.sleep(1)
    print("\n\n Unlocking Tools...")
    time.sleep(1)

    os.system("cls")
    print_banner()

    x = input("     > ")
 
    if x == 1 or '1':
        xx = input("Username > ")
        search(xx) 
    elif x == 2 or '2':
        exit()
    else:
        print("Invalid Input")
        time.sleep(3)
        os.system("cls")
        main()

def main_mac():
    print("MacOS Support Is coming Soon!")
    time.sleep(8)
    exit()

def main_linux():
    # main build
    print_banner()

    time.sleep(1)
    print("\n\n Unlocking Tools...")
    time.sleep(1)

    os.system("clear")
    print_banner()

    x = input("     > ")

    if x == 1 or '1':
        xx = input("Username > ")
        search(xx)
    elif x == 2 or '2':
        exit()
    else:
        print("Invalid Input")
        time.sleep(3)
        os.system("clear")
        main()



def main():



    if uses_win == True:
        main_win()
    elif uses_win == False:
        if uses_unix == True:
            main_linux()
        elif uses_unix == False:
            if uses_mac == True:
                main_mac()
            elif uses_mac == False:
                print("OS not supported.")
    else:
        print("OS Not Supported")

main()
