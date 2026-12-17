---
permalink: /
title: "Yunfan Lu's Academic Homepage"
excerpt: ""
author_profile: true
redirect_from:
  - /about/
  - /about.html
---

{% if site.google_scholar_stats_use_cdn %}
{% assign gsDataBaseUrl = "https://cdn.jsdelivr.net/gh/" | append: site.repository | append: "@" %}
{% else %}
{% assign gsDataBaseUrl = "https://raw.githubusercontent.com/" | append: site.repository | append: "/" %}
{% endif %}
{% assign url = gsDataBaseUrl | append: "google-scholar-stats/gs_data_shieldsio.json" %}

<span class='anchor' id='about-me'></span>

Yunfan Lu is a Research Fellow at the Hong Kong University of Science and Technology.
He received his Ph.D. from HKUST under the supervision of [Prof. Hui Xiong](https://scholar.google.com/citations?user=cVDF1tkAAAAJ&hl=en) (Fellow of AAAS, AAAI, and IEEE).
He was also a visiting researcher at the Robotics and Perception Group at the University of Zurich, hosted by [Prof. Davide Scaramuzza](https://rpg.ifi.uzh.ch/people_scaramuzza.html).
He collaborates with [Prof. Yusheng Wang](https://ywang-robot.com/) (UTokyo), [Prof. Xiaogang Xu](https://xuxiaogang.com/) (ZJU), and [Dr. Yanlin Qian](https://scholar.google.co.uk/citations?user=EMnEhLIAAAAJ&hl=en) (DJI/Hasselblad).
He received his master's degree from UCAS under Prof. Jun Xiao, with the National Scholarship (China's highest student scholarship), and his bachelor's degree from NUST.
<span class="vision-goal">His long-term goal is to build the foundational nervous system for robots, starting with the retina.</span>

Email: `luyunfan"at"ust.hk`, WeChat: `for0toinf`.


# News
- *2026.12*: &nbsp;One paper accepted at **ICLR 2027**, MambaSEE!
- *2026.11*:  Invited to give a special talk at the Chinese Institute of Electronics (CIE) Young Scientists Forum.
- *2026.07*: &nbsp;Two paper accepted at **IEEE-TMM**!
- *2026.06*: &nbsp;One paper accepted at **ECCV 2026**, HESIM!
- *2026.04*: &nbsp;Our workshop "[Event-Based Multimodal Vision](https://eventbasemultimodalvision.github.io/)" has been accepted by ECCV 2026. Stay tuned!
- *2026.03*: &nbsp;One paper accepted at **IEEE TMM**, DeblurSplat!
- *2026.02*: &nbsp;One paper accepted at **CVPR 2026**, [EvDehaze](https://evdehaze.github.io/)!
- *2025.11*: &nbsp;Two papers accepted: one at **AAAI 2025** and one at **IEEE T-AI**.!
- *2025.10*: &nbsp;Two paper accepted at **IJCV**!
- *2025.09*: &nbsp;One paper accepted at **IEEE TPAMI**!
- *2025.05*: &nbsp;One paper accepted at **IEEE TVCG**!
- *2025.03*: &nbsp;One paper accepted at **CVPR 2025**!
- *2025.01*: &nbsp;One paper accepted at **ICLR 2025**!
- *2024.06*: &nbsp;I was interviewed by **China Daily** about computational imaging with event cameras. [Read the article](https://www.chinadaily.com.cn/a/202406/19/WS6671e8b8a31095c51c50993c.html)
- *2024*: &nbsp;Two papers published at **ECCV 2024**!
- *2024*: &nbsp;Two papers published at **CVPR 2024**, including one <span class="oral-mark"> **Oral**</span>!
- *2023*: &nbsp;One Paper published at **CVPR 2023**!
- *2022*: &nbsp;One Paper published at **ECCV 2022**!


# Public Service
- I have served as a reviewer for **TPAMI, TOG, TRO, IJCV, TIP, TMM, CVPR, ICCV, ECCV, NIPS, ICLR, ICML, AAAI, IJCAI, ACM-MM, ICASSP**.
  - Awarded the 2025, 2024 Reviewer Certificate by Prof. Kyoung Mu Lee, the Editor-in-Chief  of IEEE TPAMI, for peer review contributions.


# Publications

<div class="publication-grid">

<div class='paper-box'><div class='paper-box-image'><div><div class="badge">IEEE T-MM 2026</div><img src='images/2501-eventvl.png' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

## EventVL: Understand Event Streams via Multimodal Large Language Model
Pengteng Li, Wuyang Li, Pinhao Song, Huizai Yao, <span class="author-name">Yunfan Lu∗</span>, and Hui Xiong∗


**Key Words:** Vision Large Language Model, Event Camera

[**Paper**](https://ieeexplore.ieee.org/abstract/document/11727043)
</div>
</div>

<div class='paper-box'><div class='paper-box-image'><div><div class="badge">ECCV 2026</div><img src='images/hesim/2-APS-Noise-Calibration-Pixel-Circuit.jpg' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

## Hybrid Event–Frame Sensors: Modeling, Calibration, and Simulation
<span class="author-name">Yunfan Lu </span>,
Nico Messikommer, Xiaogang Xu, Liming Chen, Yuhan Chen, Nikola Zubic, Davide Scaramuzza, Hui Xiong

**Key Words:** Hybrid Sensor, Event Camera

[**Page**](https://yunfanlu.github.io/HESIM/), [**Paper**](https://arxiv.org/pdf/2511.18037)
</div>
</div>

<div class='paper-box'><div class='paper-box-image'><div><div class="badge">CVPR 2026</div><img src='images/2603-CVPR-EvDehaze.png' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

## From Events to Clarity: The Event-Guided Diffusion Framework for Dehazing
Ling Wang\*,  <span class="author-name">Yunfan Lu * </span>, Wenzong Ma, Huizai Yao, Pengteng Li, Hui Xiong†
(\*Equal contribution)

**Key Words:** Diffusion Framework , Event Camera

[**Page**](https://evdehaze.github.io/), [**Paper**](https://arxiv.org/pdf/2511.11944v1)
</div>
</div>

<div class='paper-box'><div class='paper-box-image'><div><div class="badge">ECCV W 2026</div><img src='images/2505-event-survey.png' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

## From Events to Enhancement: A Survey on Event-Based Imaging Technologies
<span class="author-name">Yunfan Lu</span>, Xiaogang Xu, Pengteng Li, Yusheng Wang, Yi Cui, Huizai Yao, Hui Xiong

**Key Words:** Event-based imaging, Survey

[**Paper**](https://arxiv.org/pdf/2505.05488)
</div>
</div>


<div class='paper-box'><div class='paper-box-image'><div><div class="badge">IEEE-TMM</div><img src='images/2603-TMM-GS.png' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

## DeblurSplat: Traditional SfM-free 3D Gaussian Splatting with EventCamera for Robust Deblurring
Pengteng Li, Pinhao Song, Weiyu Guo, Huizai Yao, <span class="author-name">Yunfan Lu † </span>, F. Richard Yu, Hui Xiong †
*(† Corresponding author)*

**Key Words:** 3D GS, Event Camera

[**Paper**](https://arxiv.org/abs/2509.18898)
</div>
</div>

<div class='paper-box'><div class='paper-box-image'><div><div class="badge">IJCV</div><img src='images/8-hrinr.png' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

## HR-INR: Continuous Space-Time Video Super-Resolution via Event Camera
<span class="author-name">Yunfan Lu</span>, Zipeng Wang, Yusheng Wang, Hui Xiong

**Key Words:** Continuous Space-time Video Super-resolution, Event Temporal Pyramid Representation

[**Paper**](https://arxiv.org/pdf/2405.13389),
[**Code**](https://github.com/yunfanLu/HR-INR)[![GitHub stars](https://img.shields.io/github/stars/yunfanLu/HR-INR?style=social)](https://github.com/yunfanLu/HR-INR)
</div>
</div>

<!-- Under View -->
<div class='paper-box'><div class='paper-box-image'><div><div class="badge">IJCV</div><img src='images/2502-see.png' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

## SEE: See Everything Every Time - Adaptive Brightness Adjustment for Broad Light Range Images via Events
<span class="author-name">Yunfan Lu</span>, Xiaogang Xu, Hao Lu, Yanlin Qian, Pengteng Li, Huizai Yao, Bin Yang, Junyi Li, Qianyi Cai, Weiyu Guo, Hui Xiong

**Key Words:** Brightness Adjustment, Event-based Imaging, Dataset

[**Paper**](https://arxiv.org/pdf/2502.21120),
[**Code**](https://github.com/yunfanLu/SEE)[![GitHub stars](https://img.shields.io/github/stars/yunfanLu/SEE?style=social)](https://github.com/yunfanLu/SEE)
</div>
</div>


<div class='paper-box'><div class='paper-box-image'><div><div class="badge">IEEE TPAMI</div><img src='images/14-evlight++.png' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

## Low-Light Video Enhancement with an Event Camera: A Large-Scale Real-World Dataset, Novel Method, and More
Kanghao Chen\*, Guoqiang Liang\*, <span class="author-name">Yunfan Lu*</span>, Hangyu Li, Lin Wang

**Key Words:** Low-light Video Enhancement, Large-scale Dataset

[**Paper**](https://ieeexplore.ieee.org/document/11192751),
[**Code**](https://github.com/EthanLiang99/EvLight)
[![GitHub stars](https://img.shields.io/github/stars/EthanLiang99/EvLight?style=social)](https://github.com/EthanLiang99/EvLight)
</div>
</div>


<div class='paper-box'><div class='paper-box-image'><div><div class="badge">ICLR 2025</div><img src='images/0-iclr25-rgbe-isp.png' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

## RGB-Event ISP: The Dataset and Benchmark
<span class="author-name">Yunfan Lu</span>, Yanlin Qian, Ziyang Rao, Junren Xiao, Liming Chen, Hui Xiong

**Key Words:** Event Camera, Image Signal Processor, Color Correction, Denoising

[**Paper**](https://arxiv.org/abs/2501.19129), [**Code**](https://github.com/yunfanLu/RGB-Event-ISP) [![GitHub stars](https://img.shields.io/github/stars/yunfanLu/RGB-Event-ISP?style=social)](https://github.com/yunfanLu/RGB-Event-ISP)
</div>
</div>

<div class='paper-box'><div class='paper-box-image'><div><div class="badge">IEEE TVCG</div><img src='images/11-egrsvfi.png' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

## Self-supervised Learning of Event-guided Video Frame Interpolation for Rolling Shutter Frames
<span class="author-name">Yunfan Lu*</span>, Guoqiang Liang\*, Lin Wang

**Key Words:** Rolling Shutter Correction, Event-guided Video Frame Interpolation

[**Paper**](https://ieeexplore.ieee.org/stamp/stamp.jsp?arnumber=11021682),[**Code**](https://github.com/yunfanLu/Self-EvRSVFI) [![GitHub stars](https://img.shields.io/github/stars/yunfanLu/Self-EvRSVFI?style=social)](https://github.com/yunfanLu/Self-EvRSVFI)
</div>
</div>


<div class='paper-box'><div class='paper-box-image'><div><div class="badge">CVPR 2025</div><img src='images/0-cvpr25-hybrid-demosaic.png' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

## Binarized Mamba-Transformer for Lightweight Quad Bayer HybridEVS Demosaicing
Shiyang Zhou, Haijin Zeng, <span class="author-name">Yunfan Lu</span>, Tong Shao, Ke Tang, Yongyong Chen, Jie Liu, Jingyong Su

**Key Words:** Hybrid Camera, Binarized NN, HybridEVS Demosaicing

[**Paper**](https://arxiv.org/abs/2503.16134), [**Code**](https://github.com/Clausy9/BMTNet) [![GitHub stars](https://img.shields.io/github/stars/Clausy9/BMTNet?style=social)](https://github.com/Clausy9/BMTNet)
</div>
</div>


<div class='paper-box'><div class='paper-box-image'><div><div class="badge">ECCV 2024</div><img src='images/0-eccv24-uniinr.png' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

## UniINR: Unifying Spatial-Temporal INR for RS Video Correction, Deblur, and Interpolation with an Event Camera
<span class="author-name">Yunfan Lu</span>, Guoqiang Liang, Yusheng Wang, Lin Wang, Hui Xiong

**Key Words:** Rolling Shutter Correction, Deblurring, Frame Interpolation

[**Paper**](https://arxiv.org/pdf/2305.15078), [**Code**](https://github.com/yunfanLu/UniINR) [![GitHub stars](https://img.shields.io/github/stars/yunfanLu/UniINR?style=social)](https://github.com/yunfanLu/UniINR), [**Video**](https://youtu.be/Zfx9jBkSZmg)
<!-- <strong><span class='show_paper_citations' data='DhtAFkwAAAAJ:ALROH1vI_8AC'></span></strong> -->
</div>
</div>



<div class='paper-box'><div class='paper-box-image'><div><div class="badge">ECCV 2024</div><img src='images/1-eccv24-inr-event.png' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

## Revisit Event Generation Model: Self-Supervised Learning of Event-to-Video Reconstruction with Implicit Neural Representations
Zipeng Wang,<span class="author-name">Yunfan Lu</span>, Lin Wang

**Key Words:** Implicit Neural Representations, Model-based Event-to-Video Reconstruction

[**Paper**](https://arxiv.org/pdf/2407.18500), [**Code**](https://github.com/wzpscott/EvINR)[![GitHub stars](https://img.shields.io/github/stars/wzpscott/EvINR?style=social)](https://github.com/wzpscott/EvINR)

</div>
</div>

<div class='paper-box'><div class='paper-box-image'><div><div class="badge">CVPR 2024 (Oral)</div><img src='images/4-cvpr24-lowlight.png' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

## Towards Robust Event-guided Low-Light Image Enhancement: A Large-Scale Real-World Event-Image Dataset and Novel Approach <span class="oral-mark"> Oral</span>
Guoqiang Liang, Kanghao Chen, Hangyu Li,<span class="author-name">Yunfan Lu</span>, Lin Wang

**Key Words:** Low-light Enhancement, Real-world dataset

[**Paper**](https://arxiv.org/pdf/2404.00834), [**Code**](https://github.com/EthanLiang99/EvLight) [![GitHub stars](https://img.shields.io/github/stars/EthanLiang99/EvLight?style=social)](https://github.com/EthanLiang99/EvLight)
, **Dataset** [Baidu Pan](https://pan.baidu.com/s/1ad56IgSmCwDhorhwAwFlog?pwd=w7qe),[OneDrive](https://hkustgz-my.sharepoint.com/:f:/g/personal/gliang041_connect_hkust-gz_edu_cn/Ep_8Acz6cd1GjwtmEjAG0w8BkQsBWDjyHf9_56XSLTNLSw)
</div>
</div>

<div class='paper-box'><div class='paper-box-image'><div><div class="badge">CVPR W 2024</div><img src='images/3-cvpr24-demosaic.png' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

## Event Camera Demosaicing via Swin Transformer and Pixel-focus Loss
<span class="author-name">Yunfan Lu</span>, Yijie Xu, Wenzong MA, Weiyu Guo, Hui Xiong

**Key Words:** Event Camera Demosaicing, RAW domain

[**Paper**](https://arxiv.org/pdf/2404.02731), [**MIPI-2024 Workshop Report**](https://arxiv.org/pdf/2405.04867)
</div>
</div>

<div class='paper-box'><div class='paper-box-image'><div><div class="badge">CVPR 2023</div><img src='images/5-cvpr23-egvsr.png' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

## Learning Spatial-Temporal Implicit Neural Representations for Event-Guided Video Super-Resolution
<span class="author-name">Yunfan Lu</span>, Zipeng Wang, Minjie Liu, Hongjian Wang, Lin Wang

**Key Words:** Video Super-Resolution, Implicit Neural Representations

[**Paper**](https://arxiv.org/pdf/2303.13767), [**Code**](https://github.com/yunfanLu/INR-Event-VSR) [![GitHub stars](https://img.shields.io/github/stars/yunfanLu/INR-Event-VSR?style=social)](https://github.com/yunfanLu/INR-Event-VSR)
, [**Dataset**](https://pan.baidu.com/s/1_J9rNdhEjEsMSLrv5biflg) `pw: cvpr`, [**Video**](https://youtu.be/ty531p2Me7Q?si=vFSSi1L8ayyIielv)
</div>
</div>


<div class='paper-box'>
  <div class='paper-box-image'><div>
  <div class="badge">ECCV 2022</div>
    <img src='images/6-eccv22-mmp.png' alt="sym" width="100%">
  </div>
  </div>
<div class='paper-box-text' markdown="1">

## Efficient video deblurring guided by motion magnitude
Yusheng Wang,<span class="author-name">Yunfan Lu</span>, Ye Gao, Lin Wang, Zhihang Zhong, Yinqiang Zheng, Atsushi Yamashita

**Key Words:** Video Deblurring, Motion Magnitude Prior

[**Paper**](https://www.ecva.net/papers/eccv_2022/papers_ECCV/papers/136790403.pdf),
[**Code**](https://github.com/sollynoay/MMP-RNN) [![GitHub stars](https://img.shields.io/github/stars/sollynoay/MMP-RNN?style=social)](https://github.com/sollynoay/MMP-RNN)
</div>
</div>

<div class='paper-box'><div class='paper-box-image'><div><div class="badge">IEEE T-AI</div><img src='images/12-vmeta-survey.png' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

## Vetaverse: Technologies, applications, and visions toward the intersection of metaverse, vehicles, and transportation systems
Pengyuan Zhou, Jinjing Zhu, Yiting Wang,<span class="author-name">Yunfan Lu</span>, Zixiang Wei, Haolin Shi, Yuchen Ding, Yu Gao, Qinglong Huang, Yan Shi, Ahmad Alhilal, Lik-Hang Lee, Tristan Braud, Pan Hui

**Key Words:** Vehicular-Metaverse, Intelligent Transportation Systems, Immersive infotainment

[**Paper**](https://arxiv.org/pdf/2210.15109)
</div>
</div>


</div>


# Honors and Awards
<ul class="timeline-list">
  <li><em>2019</em> Scholarship of Summer School by INRIA and Institut Français.</li>
  <li><em>2018</em> China National Scholarship. (Top 0.8%).</li>
  <li><em>2017</em> Silver Medal, The ACM-ICPC Asia Regional Contest 2017 Beijing Site (rank: 34/168).</li>
  <li><em>2017</em> Bronze Medal, The CCF-CCPC China Contest 2017 Qianhuangdao Site (rank: 51/276).</li>
</ul>

# Work Experience
<table class="work-table">
  <tbody>
    <tr>
      <td>2023.09 - 2024.12</td>
      <td>HKUST, Teaching Assistant for courses Data Mining (taught by Prof. Xiong) and Autonomous AI (taught by Prof. Junwei Liang).</td>
    </tr>
    <tr>
      <td>2020.07 - 2021.04</td>
      <td>DJI, Algorithm Engineer in Shenzhen, China, Machine Learning Department, led by Dr. Menglong Zhu.</td>
    </tr>
    <tr>
      <td>2019.05 - 2020.02</td>
      <td>Tencent, Multimedia Laboratory, Research Intern in Beijing, China, led by Dr. Shan Liu.</td>
    </tr>
  </tbody>
</table>

<!-- <div id="clustrmap-container" style="width: min(360px, 92vw); height: min(360px, 92vw); display: flex; justify-content: center; align-items: center; overflow: visible; position: relative; margin: 1rem auto 0;">
  <script type="text/javascript" id="clstr_globe" src="//clustrmaps.com/globe.js?d=VbX3oPL9Em_6AJ0mfq2WBPf4-08G4ZPapaz7QR7iwaM"></script>
</div> -->
