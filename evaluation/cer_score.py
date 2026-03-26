from jiwer import cer

def compute_cer(reference, prediction):
    return cer(reference, prediction)