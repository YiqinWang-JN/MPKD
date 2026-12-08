import torch
import torch.nn.functional as F


def contrastive_kd_loss(logits_teacher, logits_student, temperature=1.0):
    batch_size = logits_teacher.shape[0]
    device = logits_teacher.device

    logits_teacher = F.normalize(logits_teacher, dim=1)
    logits_student = F.normalize(logits_student, dim=1)

    similarity = logits_teacher @ logits_student.t()
    target = torch.arange(batch_size, device=device)
    return F.cross_entropy(similarity / temperature, target)
