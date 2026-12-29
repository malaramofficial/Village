# राजस्थानी ग्रामीण किरदार — MPFB2

यह प्रोजेक्ट Blender 4.2+ और MPFB2 के लिए है।

## इसमें क्या बनेगा
- MPFB2 का मानव बेसमेश
- MPFB2 का Mixamo-compatible armature
- लाल/केसरिया साफा, मूँछ, हल्का कुर्ता, सफेद धोती और चप्पल के शुरुआती 3D accessories
- Blender project (.blend), FBX export और PNG preview

## चलाने का तरीका
1. Blender 4.2 या नया संस्करण इंस्टॉल करें।
2. MPFB2 Blender extension इंस्टॉल और enable करें।
3. MPFB2 के आवश्यक human assets उपलब्ध कराएँ।
4. Blender में Scripting workspace खोलें और create_rajasthani_character.py चलाएँ।
5. बनी हुई output फोल्डर में .blend, .fbx और preview PNG मिलेंगे।

## महत्वपूर्ण सीमा
यह शुरुआती procedural outfit prototype है। कपड़े अभी अलग mesh accessories हैं; उन्हें production-quality सिलाई/कपड़े की simulation नहीं समझें। FBX Mixamo rig सहित export करने का प्रयास करता है, लेकिन export और skinning को Blender/Mixamo में जाँचकर ही final मानें।


स्वचालित Blender बिल्ड: GitHub Actions में “Build Rajasthani Mixamo Character” workflow चलाया जाता है।
