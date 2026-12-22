# Instant Messaging and Communications System: Alkhayat Renraku24

## Alternative Names

Japanese: テキスト通話・通信サービス　「アルカヤット　れんらく２４」

## Overview

Welcome to Alkhayat Renraku24!

Alkhayat Renraku24 is a free-to-use communications service and instant messaging forum whereas people can interact with each other about several topics, especially about the beloved nation of Japan.

## Getting Started

WARNING: This website is not optimal to run on a mobile phone. It is recommended to use a large-screen device such as a PC, tablet, game console, etc., with a browser resolution of at least 800x800px.

ATTENTION: Registration of a user is required to send, edit and delete messages. Unregistered users and guests are limited to viewing messages only.

To register, a user needs to be as of the minimum age of utilising SNS in your country. If your country does not impose a minimum age, then the base requirement of registration to Alkhayat Renraku24 is at least 13 years old by default. Please consult the laws, regulations and the government of your country before registering.

If a child, therefore, a user who has not reached the age of 13 years old, were to register into the server, the administrations have every right by law of any applicable country and the benefit to keep children safe from any perceived cyberthreat to ban the user immediately.

To make an account, the following data is required:

1. Username and real name
2. Email address
3. Password
4. About section
5. Gender
6. Date of birth (abiding minimum age of social networking age in your country OR 13 years old if a law is not applicable)
7. Country of origin or residence
8. Primary language (the language you use most to communicate with others, not to be confused with native language)
9. Timezone (indicating the city of residence)

It is imperative that all provided information by the user must be completely true and accurate. False information or impersonation could lead the user to be banned from Renraku24 servers.

## User Stories

1. When a user enters the site, he/she can access the website as a guest (someone without a registered account). Guests can have full viewing access to the website, but cannot create, edit or delete anything unless logged in.

2. When a user wants to create, edit or delete any data in topics, discussions, or messages, he/she needs to make an account.

3. Upon creating an account, a user needs to not only include personal information, but also the country, language and timezone in which these shall be made public, so that users can efficiently respect cultural, lingual and time-based practises of the user.

4. The user can either navigate via entering channels or see all discussions at once.

5. The messages are sorted through, in order of descending size, channels, subchannels, topics and discussions. The user can create and edit topics, discussions and messages, but the administrator of the site can assign any channel and/or subchannel to the system. The Renraku24 server shall have exactly 32 channels, but shall have a limitless amount of subchannels (as permitted by the administrator), topics, discussions and messages that can be stored within.

    Therefore, a user cannot create channels and subchannels and such abilities are limited to administrators of the server. Furthermore, for security reasons, a channel and subchannel creation form will not be created on the website. Instead, administrators will have to use the Django administration panel to create and edit channels and subchannels.

6. --

    Each channel and subchannel shall be numbered sequentially in order of creation (channels from 1 to 32, subchannels from 1 to varied), and all data at the topic level and below, and including users themselves, shall also be identifable using a sequential number based on the category of items. Items shall also be numbered using UUIDv7, a time-ordered and lexicologically sortable hexadecimal number, which will not be used as a primary key but a secondary identifier used for debugging and reference purposes.

    b. Channels 1 to 15 represent the main channels for communication, based on the genre of discussions and messages. In these channels, a user may submit topics, discussions, and messages in either English, Japanese or both.

    c. Channel 16 is allocated for sending inquiries and complaints, as well as receiving announcements from the developer of Renraku24. In this channel, just like the preceding 15 channels, a user may only submit and receive in English and/or Japanese.

    d. Channels 17 to 32 represent channels that support languages for many audiences from countries around the world, allowing them to gather and communicate with each other seamlessly without having the need to struggle due to a language barrier. A user may submit topics, discussions and messages based on the respective language prescribed in a channel. ATTENTION: Because the developer, Fares Alkhayat, does not speak other than English and Japanese, it is deemed necessary that announcements and notifications in language-specific channels shall be transmitted using machine translation.

    PLEASE READ THIS, IF YOU ARE FROM ANY COUNTRY FROM THE EUROPEAN UNION (EU): If your language is not listed anywhere or you do not utilise any of the specified language as provided in channels from 17 to 23, please use channel 24 for any communications for any languages based on EU countries.

7. The user can also use the navbar to navigate to channels 1 to 16 at the click of a mouse using the navbar. To view all channels including other languages, the user needs to redirect using the "Channels" button.

8. Discussions and messages can be reacted by sentiment by simply upvoting or downvoting them.

9. There is no immediate reply function, so the only way to refer to someone's message is to use their message ID.

10. The user can immediately search for a channel/subchannel number or a topic/discussion ID instantaneously using the "Go to" button on the navbar.

11. On the homepage, a user can be able to spark some ideas of their discussions using news features, like foreign exchange rates and weather conditions.

12. The user can now be able to access certain databases that he/she would like to access using API calls from other websites and instantaneously gather information about desired things. (coming soon)

13. The user can be able to access the Alkhayat Super Quiz (beta) which is a quiz game created and released in 2026-10.

14. The user can be able to switch the language between English and Japanese via the navbar. (TODO: Japanese translation coming soon)

15. The user can be able to contact the Renraku24 developer using Channel 16 of the server.

## Specifications and Technical Information

### Technologies

Technology / Version | Category | Purpose |
-------------------- | -------- | ------- |
HTML5 | Markup Language | Interface and UI |
CSS3 | Markup Language | Styling and UI |
Python 3.15 (64-bit) | Programming Language | Scripting |
Django 6.1 | Web Framework | Web Integration |
PostgreSQL 18.6 | Relational Database Management Language | Databases |
pgAdmin 4 v9.18 | GUI for PostgreSQL | Databases |

### Databases

#### Settings and Basic Configurations

Parameter | Value | Notes |
--------- | ----- | ----- |
Software | PostgreSQL 18.6 | |
GUI | pgAdmin 4 v9.18 | |
Database Name | alkhayat-renraku24 | |
Encoding | UTF8 | Unicode, all languages are supported |
Collation | Japanese_Japan.932 | Encoding is arranged to standard values of codepage 932 (Japanese, Shift-JIS) |
Character Set | Japanese_Japan.932 | Encoding is arranged to standard values of codepage 932 (Japanese, Shift-JIS) |
Tables (Total) | 6 (15) | auth_user, main_app_channel, main_app_subchannel, main_app_topic, main_app_discussion, main_app,message |

#### Tables

Table | Meaning | Description |
----- | ------- | ----------- |
`auth_user` | Users | A fundamental table consisting of all users and information of users present in the Renraku24 server. Each user shall be identified using a `id` as its primary key. |
`main_app_channel` | Channels | A table consisting of all channels in the server. All items in all five levels shall utilise an `id` whereas it is a primary key and a `uuid` which is not a primary key but a secondary identifier used for reference and debugging purposes. Every `id` shall use an auto-incrementing sequential number, `serial` (otherwise known as a sequential `int`) to identify items in each category. |
`main_app_subchannel` | Subchannels | A table consisting of all subchannels present in the server. As mentioned, subchannels and items below itshall use `serial` for numbering. Furthermore, subchannels shall be under relations to their own respective channels using `channel_id_id` as its relational point. |
`main_app_topic` | Topics | A table consisting of all registered topics in the server. Topics shall be related to respective subchannels using `id` numbers categorised under `subchannel_id_id`. |
`main_app_discussion` | Discussions | A table consisting of all registered discussions in the server. Discussions shall be related to respective topics using `topic_id_id`, where both `id` numbers shall be related to each other. |
`main_app_message` | Messages | A table consisting of all registered messages in the server. Discussions shall be related to respective topics using `discussion_id_id`, where both `id` numbers shall be related to each other. |

## Comparison between Renraku and Renraku24

Feature | Renraku (Legacy) | Renraku24 (Current) |
------- | ---------------- | ------------------- |
Release Date | 2026-11-09 | 2026-12-24 |
Status | Discontinued | Active |
Languages | EJS, JS, CSS3 | Python, HTML5, CSS3 |
Databases | MongoDB | PostgreSQL (SQL) |
Framework | Node.js | Django |
Administrated Channels | 8 (4 channels + 4 misc channels) | 32 (16 channels + 16 language-specific channels) |
ID Conventions | UUIDv7 | 64-bit sequential numbering (+ UUIDv7) |
Password Hashing Algorithm | bcrypt | Argon2id |
Interface Languages | English | English and Japanese (coming soon) |
Main Channel/Message Languages | English | English and Japanese (channels 1 to 16) |
Language-specific Channels | - | French, Spanish, German, Italian, Dutch, Portuguese, Swedish, Norwegian, Danish, Faroese, Icelandic, Finnish, Estonian, Arabic, Korean, Traditional Chinese, Simplified Chinese, Indonesian, Malay, Vietnamese, Thai and other languages originated in EU (channels 17 to 32) |
Appearance and Styling | Dark but graphic and illustrative | Terminal-like atmosphere |
Font | Murecho (sans-serif proportional Japanese-only font) | Noto Sans Mono / Sans JP, KR, TC, SC, Arabic, Thai (a combination of monospaced/sans-serif fonts supporting not only Latin, but also including Japanese, Korean, Chinese, Arabic and Thai scripts) |

### Main Channel Numbers and Supported Languages

The first 16 channels are the main channels, intended for communication in English, Japanese or both, as follows:

Channel Numbers | Channel |
--------------- | ------------------ |
1 | Japan (General) |
2 | Science and Technology |
3 | Business, Finance and Commerce |
4 | Gourmet |
5 | Entertainment and Pop Culture |
6 | Health |
7 | The World |
8 | Society, Ethics and Law |
9 | Places and Travel |
10 | Sports and Leisure |
11 | Gaming |
12 | Education |
13 | Politics |
14 | Community Contributions |
15 | Miscellaneous |
16 | Renraku24 Contact and Information |
17 ~ 32 | Language-specific Channels |

This website and its database are using the global UTF-8 encoding. All languages should be entirely supported.

Channel Numbers | Supported Language |
--------------- | ------------------ |
1 ~ 16 | English, Japanese (日本語) |
17 | French (Français) |
18 | Spanish (Español) |
19 | German (Deutsch) |
20 | Italian (Italiano) |
21 | Dutch (Nederlands) |
22 | Portuguese (Português) |
23 | Nordic Languages: Swedish, Norwegian, Danish, Faroese, Icelandic, Finnish and Estonian (Svenska/Norsk/Dansk/Føroyskt/íslenska/Suomi/Eesti) |
24 | European Union (EU) member and  country languages other than specified |
25 | Arabic (العربية) |
26 | Korean (한국어) |
27 | Traditional Chinese (繁體中文) |
28 | Simplified Chinese (简体中文) |
29 | Indonesian (Bahasa Indonesia) |
30 | Malay (Bahasa Melayu) |
31 | Vietnamese (Tiếng Việt) |
32 | Thai (ภาษาไทย) |

For channels 23 and 24, since they are intended to have multiple languages, it is recommended (but not mandatory) to insert language labels when presenting a topic or discussion, e.g., a language name or ISO 639 language code in the beginning of the title would be sufficient.

## News Sources

Due to copyright law and regulations regarding the use of RSS feeds among Japanese and international news agencies, Renraku24 shall not use any RSS files or feeds on its website. Apologies for the inconvenience. Instead, for safe interaction and influence, Japanese and international news agencies shall be used in a permissible manner within this site simply by linking them to their respective sites. This is also applicable to redirecting to RSS retrieval sites, given that users in Renraku24 are warned to only use these RSS feeds for personal use only. This way, users can immediately enter news sites and explore Japan and the world on their own without having to rely on Renraku24.

Widget | Category | Source | Language |
----------------- | -------- | ------ | -------- |
Currencies/Stocks | Finance | TradingView | English |
Weather in Tokyo | Weather | sitecreation.co.jp | Japanese |

## Contribution Covenant

All administrators, moderators, users and guests in Renraku24 and GitHub contributors and all those involved in this project are subject to all terms of the Contributor Covenant, version 3.0, which is attached and pushed in this repository.

The Covenant is available for viewing in both English and Japanese.
