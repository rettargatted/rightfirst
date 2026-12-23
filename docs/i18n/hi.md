<!-- Made by scripts/build.py from packaging/i18n/hi.txt: edit that file -->
<p align="center"><img src="../../assets/cover-en.png" alt="taskoutfit" width="100%"></p>

<h1 align="center">taskoutfit</h1>

<p align="center"><b>AI सहायकों के लिए गुणवत्ता की परत। यह काम को स्पष्ट करती है, संबंधित पेशे के नियम लागू करती है और काम पूरा बताने से पहले परिणाम की जाँच करती है।</b></p>

<p align="center" id="languages">
<a href="../../README.md">English</a> · <a href="../../docs/i18n/uk.md">Українська</a> · <a href="../../README.ru.md">Русский</a> · <a href="../../docs/i18n/zh.md">简体中文</a> · <a href="../../docs/i18n/es.md">Español</a> · <a href="../../docs/i18n/pt.md">Português (Brasil)</a> · <a href="../../docs/i18n/fr.md">Français</a> · <a href="../../docs/i18n/de.md">Deutsch</a> · <a href="../../docs/i18n/ja.md">日本語</a> · <a href="../../docs/i18n/ko.md">한국어</a> · <b>हिन्दी</b> · <a href="../../docs/i18n/it.md">Italiano</a>
</p>

<p align="center"><sub>यह मुख्य बातों का अनुवाद है। पूरा और नवीनतम संस्करण: <a href="../../README.md">English</a></sub></p>

## इंस्टॉलेशन

**आपके AI के लिए एक संदेश।** यह पाठ कॉपी करें और उस AI प्रोग्राम को भेजें जिसका आप उपयोग करते हैं। वह पहचानता है कि वह किस प्रोग्राम में चल रहा है, प्लगइन इंस्टॉल करता है और उसकी सेटिंग करता है। प्रोग्राम आपसे अपने कमांड की अनुमति माँग सकता है।

```text
मेरे लिए taskoutfit इंस्टॉल करें और उसकी सेटिंग करें: https://github.com/rettargatted/taskoutfit
https://raw.githubusercontent.com/rettargatted/taskoutfit/main/INSTALL.md पढ़ें और उस प्रोग्राम वाले भाग का पालन करें जिसमें आप चल रहे हैं।
सभी चरण स्वयं पूरे करें, अनुशंसित सेटिंग चुनें और परिणाम जाँचें। मुझसे केवल वही पूछें जो मेरे बिना संभव नहीं है।
मेरी सेटिंग, फ़ाइलें और अन्य प्लगइन जैसे हैं वैसे ही रहने दें।
यदि आपके पास मेरे कंप्यूटर तक पहुँच नहीं है, तो कुछ भी इंस्टॉल नहीं हो सकता। यह एक वाक्य में बताएँ, Claude Code, Codex और Gemini CLI को ऐसे प्रोग्राम के रूप में बताएँ जहाँ यह संदेश सब कुछ इंस्टॉल करता है, और अब से इस चैट में उस पेज के नियमों का पालन करें।
यदि पेज भी न खुले, तो अब से इस चैट में इन नियमों का पालन करें: अनुरोध को उसके उद्देश्य से समझें, तथ्य जाँचें, आँकड़ों की गणना करें, परिणाम का अनुरोध से मिलान करें और बताएँ कि क्या नहीं जाँचा गया।
```

वेबसाइट पर चलने वाली चैट प्रोग्राम इंस्टॉल नहीं कर सकती। वहाँ यही पाठ वर्तमान चैट पर नियम लागू करता है।

## मैन्युअल इंस्टॉलेशन

स्वयं इंस्टॉल करने के लिए अपने अनुकूल भाग खोलें। इसके बाद एक नई चैट खोलें।

<details>
<summary><b>Claude Code</b></summary>

टर्मिनल में यह कमांड चलाएँ, फिर नई चैट खोलें। पहले संदेश के साथ एक छोटा सेटअप शुरू होता है।

```bash
claude plugin install taskoutfit --marketplace rettargatted/taskoutfit
```

</details>

<details>
<summary><b>GitHub Copilot CLI</b></summary>

टर्मिनल में चलाएँ:

```bash
copilot plugin marketplace add rettargatted/taskoutfit
copilot plugin install taskoutfit@taskoutfit
```

</details>

<details>
<summary><b>VS Code</b></summary>

कमांड पैलेट खोलें, **Chat: Install Plugin from Source** चुनें और यह पता दर्ज करें:

```
https://github.com/rettargatted/taskoutfit
```

</details>

<details>
<summary><b>Codex</b></summary>

टर्मिनल में चलाएँ, फिर Codex में `/hooks` लिखें और taskoutfit के हुक स्वीकृत करें:

```bash
codex plugin marketplace add rettargatted/taskoutfit
codex plugin add taskoutfit@taskoutfit
```

</details>

<details>
<summary><b>Gemini CLI</b></summary>

टर्मिनल में चलाएँ और प्रोग्राम के पूछने पर इंस्टॉलेशन की पुष्टि करें:

```bash
gemini extensions install https://github.com/rettargatted/taskoutfit --ref gemini
```

</details>

<details>
<summary><b>Cursor</b></summary>

टर्मिनल में चलाएँ, फिर Cursor को पुनः आरंभ करें:

```bash
git clone https://github.com/rettargatted/taskoutfit ~/taskoutfit
mkdir -p ~/.cursor/plugins/local
cp -R ~/taskoutfit/plugin ~/.cursor/plugins/local/taskoutfit
```

</details>

<details>
<summary><b>OpenCode</b></summary>

टर्मिनल में चलाएँ:

```bash
opencode plugin add 'github:rettargatted/taskoutfit::path:plugin'
```

</details>

<details>
<summary><b>Qwen Code</b></summary>

टर्मिनल में चलाएँ और प्रोग्राम के पूछने पर इंस्टॉलेशन की पुष्टि करें:

```bash
git clone -b qwen https://github.com/rettargatted/taskoutfit ~/taskoutfit-qwen
qwen extensions install ~/taskoutfit-qwen
```

</details>

<details>
<summary><b>Factory Droid</b></summary>

टर्मिनल में चलाएँ:

```bash
droid plugin marketplace add https://github.com/rettargatted/taskoutfit
droid plugin install taskoutfit@taskoutfit --scope user
```

</details>

<details>
<summary><b>Google Antigravity</b></summary>

टर्मिनल में चलाएँ और प्रोग्राम के पूछने पर इंस्टॉलेशन की पुष्टि करें:

```bash
git clone -b antigravity https://github.com/rettargatted/taskoutfit ~/taskoutfit-antigravity
agy plugin install ~/taskoutfit-antigravity
```

</details>

<details>
<summary><b>एक साथ कई प्रोग्राम, केवल पाठ के रूप में</b></summary>

इंस्टॉलर मिले हुए प्रोग्रामों में नियम और कौशल जोड़ता है, बिना अपने आप चलने वाले कोड के। यह हर नियोजित परिवर्तन दिखाता है और आपकी पुष्टि के बाद ही आगे बढ़ता है।

```bash
git clone https://github.com/rettargatted/taskoutfit ~/taskoutfit
python3 ~/taskoutfit/install.py
```

</details>

<details>
<summary><b>वेबसाइट पर चैट: ChatGPT, Gemini, Claude</b></summary>

ये कमांड `taskoutfit-for-chats` फ़ोल्डर बनाते हैं, जिसमें चैट की सेटिंग के लिए संक्षिप्त नियम और उन सेवाओं में अपलोड करने के लिए कौशल होते हैं जो इसकी अनुमति देती हैं।

```bash
git clone https://github.com/rettargatted/taskoutfit ~/taskoutfit
python3 ~/taskoutfit/scripts/setup.py chat ~
```

</details>

प्रत्येक प्लगइन का दायरा और स्थिति: [PLUGINS](../PLUGINS.md)

आवश्यक: Python 3.9 या नया संस्करण। कोई और निर्भरता नहीं।

## व्यवहार में अंतर

| अनुरोध | नियमों के बिना आम परिणाम | taskoutfit के साथ |
|---|---|---|
| “हमारे कैफ़े के लिए पेज बनाओ” | पेज तुरंत बन जाता है, पर कीमतें मनगढ़ंत होती हैं और फ़ोन पर जाँच नहीं होती | पहले पाठक, सामग्री और स्वीकृति के मानदंड तय होते हैं। पेज को फ़ोन और कंप्यूटर की चौड़ाई पर देखा जाता है और जो जानकारी नहीं मिली उसकी सूची दी जाती है |
| “अब भी काम नहीं कर रहा” | एक और अनुमान आज़माया जाता है | गड़बड़ी दोहराई जाती है, कारण खोजकर ठीक किया जाता है और मूल स्थिति फिर से चलाई जाती है |
| “कीमतें यूरो में, पहले भी कहा था” | अगली चैट में निर्देश खो जाता है | निर्देश सहेजा जाता है और बाद की चैट में लागू होता है |
| “TCP और UDP में क्या अंतर है?” | एक उत्तर | एक उत्तर, बिना किसी अतिरिक्त प्रक्रिया के |

## यह कैसे काम करता है

<p align="center"><img src="../../assets/demo-en.gif" alt="यह कैसे काम करता है" width="100%"></p>

हर अनुरोध को काम की मात्रा और गलती की कीमत के अनुसार पाँच में से एक स्तर मिलता है। चुनाव अपने आप होता है, किसी कमांड की ज़रूरत नहीं। प्रश्न में कोई अतिरिक्त प्रक्रिया नहीं जुड़ती; महत्वपूर्ण काम में पेशेवर नियम और स्वतंत्र जाँच जुड़ती है; अति महत्वपूर्ण परियोजना में विस्तृत विवरण, काम, समीक्षा और परीक्षण के लिए अलग एजेंट और तीन सदस्यों की परिषद जुड़ती है।

<p align="center"><img src="../../assets/levels-en.png" alt="पाँच स्तर, प्रश्न से लेकर अति महत्वपूर्ण परियोजना तक" width="100%"></p>

Claude Code में जब तक कोई ज़रूरी जाँच बाकी है, प्रोग्राम काम लौटा देता है। लौटाने की संख्या सीमित है और जो जाँच पूरी नहीं हुई उसका नाम उत्तर में दिया जाता है। [HOW-IT-WORKS](../HOW-IT-WORKS.md)

## पेशे और काम

142 पेशों और कामों के नियम, काम के 426 तरीके और 13 विस्तृत मानक। हर अनुरोध के लिए लागू नियम चुने जाते हैं और केवल वही लोड होते हैं; बाकी चैट में जगह नहीं लेते।

<p align="center"><a href="../PROFESSIONS.md"><img src="../../assets/professions-en.png" alt="पेशे और काम" width="100%"></a></p>

स्वास्थ्य, कानून, वित्त और निर्माण के कार्ड में काम के सामान्य नियम हैं। वे लाइसेंस प्राप्त विशेषज्ञ की जगह नहीं लेते।

## घटक

| घटक | कार्य |
|---|---|
| **checks** | हर अनुरोध के लिए जाँच की गहराई तय करता है |
| **briefs** | छोटे अनुरोध को विस्तृत विवरण में बदलता है |
| **professional rules** | संबंधित पेशे के मानक लागू करता है |
| **corrections** | उपयोगकर्ता के सुधार सहेजता है और बाद में लागू करता है |
| **working rules** | अनुमान की जगह जाँच की माँग करता है और अनुरोध से बाहर कोई बदलाव नहीं करने देता |
| **planner** | कई चैट में फैली बड़ी परियोजनाएँ सँभालता है |
| **prompt writer** | अन्य AI टूल के लिए प्रॉम्प्ट तैयार करता है: चित्र, वीडियो, आवाज़ और कोड |
| **strict check** | स्वास्थ्य, धन, कानून और स्थायी रूप से हटाने के मामलों में विस्तृत समीक्षा करता है |
| **tool offers** | जाँची हुई सूची से टूल सुझाता है। इंस्टॉल करने के लिए अनुमति ज़रूरी है |
| **my skills** | पहले से इंस्टॉल स्किल का ध्यान रखता है |
| **model choice** | Claude Code में हर अनुरोध को उपयुक्त मॉडल देता है, चैट के लिए चुने गए मॉडल से ऊपर कभी नहीं |
| **command guard** | काम नष्ट कर सकने वाली कमांड को आपकी सहमति तक रोकता है |
| **short output** | टेस्ट और बिल्ड का लंबा आउटपुट छोटा करता है। त्रुटियाँ पूरी रहती हैं और पूरा पाठ फ़ाइल में रखा जाता है |
| **continuation** | चैट कहाँ रुकी यह दर्ज करता है, ताकि उसी फ़ोल्डर की अगली चैट आगे बढ़ सके |
| **backups** | हर सप्ताह Claude की सेटिंग की स्थानीय प्रति बनाता है |

अपने अनुरोध हिंदी में लिखें; उत्तर भी हिंदी में मिलेंगे। कमांड सभी भाषाओं में एक जैसी हैं:

| संदेश | प्रभाव |
|---|---|
| `taskoutfit off briefs` / `taskoutfit on briefs` | एक घटक को बंद या चालू करता है |
| `taskoutfit off` / `taskoutfit off everywhere` | इस चैट में या सभी चैट में taskoutfit को रोकता है |
| `taskoutfit 1: …` | स्तर को 0 से 4 तक स्वयं तय करता है |
| `remember: …` | बाद की सभी चैट के लिए नियम सहेजता है |
| `continue the last chat` | इस फ़ोल्डर की पिछली चैट जहाँ रुकी थी वहीं से आगे बढ़ता है |
| `taskoutfit usage` | पिछले दिनों का उपयोग मॉडल और परियोजना के अनुसार दिखाता है |
| `taskoutfit status` | मॉडल को बुलाए बिना स्वयं की जाँच करता है |

## मौजूदा कॉन्फ़िगरेशन

taskoutfit मौजूदा कॉन्फ़िगरेशन के साथ काम करता है। अनुरोध पर यह CLAUDE.md, नियमों और स्किल की समीक्षा करके सुधार सुझाता है। हर बदलाव पूरा दिखाया जाता है और केवल अनुमति के बाद किया जाता है; पुराने संस्करण रखे जाते हैं और वापस लाए जा सकते हैं।

यदि आप किसी दूसरे प्रोजेक्ट से आ रहे हैं, तो बारह जाने-माने प्रोजेक्ट की तालिका बताती है कि किसकी जगह क्या है। [SWITCHING](../SWITCHING.md)

## संगतता

| प्रोग्राम | स्थिति | मॉडल |
|---|---|---|
| Claude Code | **जाँचा हुआ** | हर अनुरोध के लिए taskoutfit चुनता है |
| Gemini CLI | **जाँचा हुआ** | taskoutfit सरल प्रश्नों को Pro से Flash पर भेजता है (प्रायोगिक) |
| OpenCode | **जाँचा हुआ** | taskoutfit सरल प्रश्नों को उसी प्रदाता के सस्ते मॉडल पर भेजता है (प्रायोगिक) |
| GitHub Copilot CLI, Codex | **जाँचा हुआ** | आपका चुना हुआ मॉडल |
| VS Code, Cursor, Qwen Code, Google Antigravity, Factory Droid | प्रायोगिक | आपका चुना हुआ मॉडल |

**जाँचा हुआ**: इंस्टॉल किया गया और प्रोग्राम में लोड होने की पुष्टि हुई। **प्रायोगिक**: प्रोग्राम के आधिकारिक दस्तावेज़ों के अनुसार बनाया गया, पर उसमें अभी पुष्टि नहीं हुई। जो प्रोग्राम प्लगइन को मॉडल बदलने नहीं देता, उसमें केवल यही सुविधा नहीं है।

## सुरक्षा और गोपनीयता

- कोई सर्वर, खाता, टेलीमेट्री या बैकग्राउंड सेवा नहीं
- कोई पासवर्ड या कुंजी नहीं माँगी जाती
- सारा डेटा आपके कंप्यूटर पर रहता है और पूरी तरह हटाया जा सकता है

[SECURITY](../../SECURITY.md)

## इसकी कीमत क्या है?

taskoutfit निःशुल्क है। Opus वाली Claude Code चैट में साधारण अनुरोध ने taskoutfit के बिना की तुलना में 45 से 61% कम उपयोग किया, क्योंकि उत्तर Sonnet देता है; महत्वपूर्ण अनुरोध ने 10 से 14% अधिक उपयोग किया, क्योंकि उसके बाद जाँच होती है। Sonnet वाली चैट में सरल प्रश्न ने 82 से 88% कम उपयोग किया, क्योंकि उत्तर Haiku देता है; वहाँ बाकी अनुरोध सस्ते नहीं हैं। [MEASUREMENTS](../MEASUREMENTS.md#cost-since-080)

## अपडेट और हटाना

| | Claude Code | अन्य प्रोग्राम |
|---|---|---|
| अपडेट करें | `claude plugin update taskoutfit@taskoutfit` | [PLUGINS](../PLUGINS.md) |
| हटाएँ | `remove taskoutfit completely`, `claude plugin uninstall taskoutfit@taskoutfit` | [PLUGINS](../PLUGINS.md) |

<sub>एक स्वतंत्र परियोजना, जिसका Anthropic या अन्य प्रोग्रामों के निर्माताओं से कोई संबंध नहीं है। [MIT](../../LICENSE)</sub>
