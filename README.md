---
license: cc-by-nc-4.0
pipeline_tag: fill-mask
widget:
- text: >-
    The most trusted online bulk <mask> seller in the world -Consistent 90%+
    purity -All shipments straight off the brick. 250-500g orders received a
    portion of a stamped brick. At 1000g, full stamped bricks are shipped. -We
    utilize the best packaging equipment available for the highest level of
    stealth and security.
extra_gated_prompt: >-
  DarkBERT is available for access upon request. Users may submit their request
  using the form below, which includes the name of the user, the user’s
  institution, the user’s email address that matches the institution, and the
  purpose of usage. By requesting and downloading DarkBERT, the user agrees to
  the following: the user acknowledges that the use of this model is restricted
  to research and/or academic purposes only. Access to the model will be granted
  after the request is manually reviewed. A request may be declined if it does
  not sufficiently describe research purposes that follow the ACM Code of Ethics
  (https://www.acm.org/code-of-ethics). The information provided by the
  requesting user will not be used in any way except for sending the dataset to
  the user and keeping track of request history for DarkBERT. By requesting for
  the model, the user agrees to our collection of the provided information. This
  model shall only be used for non-profit research purposes and in a manner
  consistent with fair practice. Do not redistribute this dataset to others. The
  user should indicate the source of this model (found at the bottom of the
  page) when using or citing the model in their research or article.
extra_gated_fields:
  E-mail: text
  Full Name: text
  Institution / Organization / University: text
  Position (ex doctoral student, professor, researcher, etc): text
  Purpose of Usage (Please describe the purpose of usage in as much detail as possible): text
  Country: text
  I have read the conditions and agree to use this model for ethical, non-commercial use ONLY: checkbox
  A request cannot be modified once submitted; I understand that requests with incomplete, insufficient, or inaccurate information will be rejected: checkbox
language:
- en
---

# DarkBERT
A BERT-like model pretrained with a Dark Web corpus as described in "DarkBERT: A Language Model for the Dark Side of the Internet (ACL 2023)"

# Conditions
DarkBERT is available for access upon request. Users may
  submit their request using the form below, which includes the name of the
  user, the user’s institution, the user’s email address that matches the
  institution, and the purpose of usage. By requesting and downloading DarkBERT,
  the user agrees to the following: the user acknowledges that the use of this
  model is restricted to research and/or academic purposes only. Access to the
  model will be granted after the request is manually reviewed. A request may be
  declined if it does not sufficiently describe research purposes that follow
  the ACM Code of Ethics (https://www.acm.org/code-of-ethics). The information
  provided by the requesting user will not be used in any way except for sending
  the dataset to the user and keeping track of request history for DarkBERT. By
  requesting for the model, the user agrees to our collection of the provided
  information. This model shall only be used for non-profit research purposes
  and in a manner consistent with fair practice. Do not redistribute this
  dataset to others. The user should indicate the source of this model (found at
  the bottom of the page) when using or citing the model in their research or
  article.

## What is included?
The preprocessed version of DarkBERT can be found in the repository.
We also plan to upload the benchmark datasets very soon on the `benchmark-dataset` directory.

## Citation
If you are using the DarkBERT model, please cite the following paper accordingly:
```
Youngjin Jin, Eugene Jang, Jian Cui, Jin-Woo Chung, Yongjae Lee, and Seungwon Shin. 2023. DarkBERT: A Language Model for the Dark Side of the Internet. In Proceedings of the 61st Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), pages 7515–7533, Toronto, Canada. Association for Computational Linguistics.
```