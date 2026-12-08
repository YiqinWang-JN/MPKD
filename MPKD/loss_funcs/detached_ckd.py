import torch
import torch.nn.functional as F


def detached_contrastive_kd_loss(logits_teacher, logits_student, temperature=1.0):
    batch_size = logits_teacher.shape[0]
    device = logits_teacher.device

    logits_teacher = F.normalize(logits_teacher.detach(), dim=1)
    logits_student = F.normalize(logits_student, dim=1)

    similarity = logits_teacher @ logits_student.t()
    target = torch.arange(batch_size, device=device)
    return F.cross_entropy(similarity / temperature, target)


def detached_symmetric_contrastive_kd_loss(
    logits_teacher,
    logits_student,
    temperature=1.0,
    teacher_to_student_weight=0.5,
    student_to_teacher_weight=0.5,
):
    teacher_to_student = detached_contrastive_kd_loss(
        logits_teacher, logits_student, temperature=temperature
    )
    student_to_teacher = detached_contrastive_kd_loss(
        logits_student, logits_teacher, temperature=temperature
    )
    weight_sum = teacher_to_student_weight + student_to_teacher_weight
    if weight_sum == 0:
        return teacher_to_student * 0.0

    return (
        teacher_to_student_weight * teacher_to_student
        + student_to_teacher_weight * student_to_teacher
    ) / weight_sum
