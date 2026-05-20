// 永久保留 [KEEP]
---
type: 知识卡片
title: libjpeg_turbo_20260225
year: 无
basic_discipline: 无
domain_code: 无
domain_name: 无
major_code: 无
major_name: 无
discipline_code: 无
discipline_name: 无
industry: 无
tags: ["概念型", "中级"]
source: 02_知识库\\02_通用知识库\\01_事实型知识库\\libjpeg_turbo_20260225.md
card_id: CARD_20260304215207_0644
card_type: 概念笔记
knowledge_type: 概念型
question_type: 概念解释
difficulty_level: 中级
confidence: 0.95
quality_score: 9.5
updated: "2026-03-04T22:48:48.017956"
version: 1.0
---
{
  "source_path": "f:\\软件开发\\OB批处理\\OBP_01_Engine\\01_功能脚本\\04_DomainKB\\markdown\\libjpeg_turbo.md",
  "file_name": "libjpeg_turbo.md",
  "category": "其他文档",
  "size": 5755,
  "content": "libjpeg-turbo Licenses\n======================\n\nlibjpeg-turbo is covered by two compatible BSD-style open source licenses:\n\n- The IJG (Independent JPEG Group) License, which is listed in\n  [README.ijg](README.ijg)\n\n  This license applies to the libjpeg API library and associated programs,\n  including any code inherited from libjpeg and any modifications to that\n  code.  Note that the libjpeg-turbo SIMD source code bears the\n  [zlib License](https://opensource.org/licenses/Zlib), but in the context of\n  the overall libjpeg API library, the terms of the zlib License are subsumed\n  by the terms of the IJG License.\n\n- The Modified (3-clause) BSD License, which is listed below\n\n  This license applies to the TurboJPEG API library and associated programs, as\n  well as the build system.  Note that the TurboJPEG API library wraps the\n  libjpeg API library, so in the context of the overall TurboJPEG API library,\n  both the terms of the IJG License and the terms of the Modified (3-clause)\n  BSD License apply.\n\n\nComplying with the libjpeg-turbo Licenses\n=========================================\n\nThis section provides a roll-up of the libjpeg-turbo licensing terms, to the\nbest of our understanding.  This is not a license in and of itself.  It is\nintended solely for clarification.\n\n1.  If you are distributing a modified version of the libjpeg-turbo source,\n    then:\n\n    1.  You cannot alter or remove any existing copyright or license notices\n        from the source.\n\n        **Origin**\n        - Clause 1 of the IJG License\n        - Clause 1 of the Modified BSD License\n        - Clauses 1 and 3 of the zlib License\n\n    2.  You must add your own copyright notice to the header of each source\n        file you modified, so others can tell that you modified that file.  (If\n        there is not an existing copyright header in that file, then you can\n        simply add a notice stating that you modified the file.)\n\n        **Origin**\n        - Clause 1 of the IJG License\n        - Clause 2 of the zlib License\n\n    3.  You must include the IJG README file, and you must not alter any of the\n        copyright or license text in that file.\n\n        **Origin**\n        - Clause 1 of the IJG License\n\n2.  If you are distributing only libjpeg-turbo binaries without the source, or\n    if you are distributing an application that statically links with\n    libjpeg-turbo, then:\n\n    1.  Your product documentation must include a message stating:\n\n        This software is based in part on the work of the Independent JPEG\n        Group.\n\n        **Origin**\n        - Clause 2 of the IJG license\n\n    2.  If your binary distribution includes or uses the TurboJPEG API, then\n        your product documentation must include the text of the Modified BSD\n        License (see below.)\n\n        **Origin**\n        - Clause 2 of the Modified BSD License\n\n3.  You cannot use the name of the IJG or The libjpeg-turbo Project or the\n    contributors thereof in advertising, publicity, etc.\n\n    **Origin**\n    - IJG License\n    - Clause 3 of the Modified BSD License\n\n4.  The IJG and The libjpeg-turbo Project do not warrant libjpeg-turbo to be\n    free of defects, nor do we accept any liability for undesirable\n    consequences resulting from your use of the software.\n\n    **Origin**\n    - IJG License\n    - Modified BSD License\n    - zlib License\n\n\nThe Modified (3-clause) BSD License\n===================================\n\nCopyright (C)2009-2024 D. R. Commander.  All Rights Reserved.<br>\nCopyright (C)2015 Viktor Szathmáry.  All Rights Reserved.\n\nRedistribution and use in source and binary forms, with or without\nmodification, are permitted provided that the following conditions are met:\n\n- Redistributions of source code must retain the above copyright notice,\n  this list of conditions and the following disclaimer.\n- Redistributions in binary form must reproduce the above copyright notice,\n  this list of conditions and the following disclaimer in the documentation\n  and/or other materials provided with the distribution.\n- Neither the name of the libjpeg-turbo Project nor the names of its\n  contributors may be used to endorse or promote products derived from this\n  software without specific prior written permission.\n\nTHIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS \"AS IS\",\nAND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE\nIMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE\nARE DISCLAIMED.  IN NO EVENT SHALL THE COPYRIGHT HOLDERS OR CONTRIBUTORS BE\nLIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR\nCONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF\nSUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS\nINTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN\nCONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE)\nARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE\nPOSSIBILITY OF SUCH DAMAGE.\n\n\nWhy Two Licenses?\n=================\n\nThe zlib License could have been used instead of the Modified (3-clause) BSD\nLicense, and since the IJG License effectively subsumes the distribution\nconditions of the zlib License, this would have effectively placed\nlibjpeg-turbo binary distributions under the IJG License.  However, the IJG\nLicense specifically refers to the Independent JPEG Group and does not extend\nattribution and endorsement protections to other entities.  Thus, it was\ndesirable to choose a license that granted us the same protections for new code\nthat were granted to the IJG for code derived from their software.\n",
  "processing_time": 0.00012445449829101562,
  "processed_at": "2026-02-01 13:15:39"
}
## 相关文档
- [[skill_f4df0e96_skill_ed4b151e_aesthetics_skill_tree_summary_20260122_101714_20260128_034648|..\02_文档\02_人类工作能力模型层\2-核心技能\skill_f4df0e96_skill_ed4b151e_aesthetics_skill_tree_summary_20260122_101714_20260128_034648.md]]
- [[skill_b814cbb3_skill_f95caa5a_aesthetics_skill_tree_summary_20260122_101729_2_20260128_034648|..\02_文档\02_人类工作能力模型层\2-核心技能\skill_b814cbb3_skill_f95caa5a_aesthetics_skill_tree_summary_20260122_101729_2_20260128_034648.md]]
- [[expert-biz-doctor_6A_workflow|expert-biz-doctor_6A_workflow.md]]
- [[expert_discussion_report_20260224_190514|expert_discussion_report_20260224_190514.md]]
- [[implementation_report_2026-02-21|implementation_report_2026-02-21.md]]
- [[skill_a8fe6789_skill_094bca7f_aesthetics_skill_tree_summary_20260122_102309_20260128_034648|..\02_文档\02_人类工作能力模型层\2-核心技能\skill_a8fe6789_skill_094bca7f_aesthetics_skill_tree_summary_20260122_102309_20260128_034648.md]]
- [[skill_4bfee10f_aesthetics_skill_tree_summary_20260122_101915_2_20260128_034648|..\02_文档\02_人类工作能力模型层\2-核心技能\skill_4bfee10f_aesthetics_skill_tree_summary_20260122_101915_2_20260128_034648.md]]
- [[skill_8fd48dc5_aesthetics_skill_tree_summary_20260122_101932_1_20260128_034648|..\02_文档\02_人类工作能力模型层\2-核心技能\skill_8fd48dc5_aesthetics_skill_tree_summary_20260122_101932_1_20260128_034648.md]]
- [[learning-hacker_workbench|..\04_历史事件知识库\learning-hacker_workbench.md]]
- [[learning-hacker_最佳实践配置|..\04_历史事件知识库\learning-hacker_最佳实践配置.md]]