notas_alunos = {
    "Carlos": [8.0, 7.5, 9.0],
    "Beatriz": [6.0, 5.5, 7.0],
    "Rafael": [9.5, 8.5, 10.0],
    "Juliana": [7.0, 6.5, 7.0]
}

print("Alunos com média acima de 7:")
for aluno, notas in notas_alunos.items():
    media = sum(notas) / len(notas)
    if media > 7:
        print(f"- {aluno}: média {media:.2f}")