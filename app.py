from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        nama = request.form.get('nama', '').strip()
        nim = request.form.get('nim', '').strip()
        kelas = request.form.get('kelas', '').upper() 
        
 
        errors = []
        
        if not nama:
            errors.append("Nama harus diisi")
        elif any(char.isdigit() for char in nama):
            errors.append("Nama tidak boleh mengandung angka")
        
        if not nim:
            errors.append("NIM harus diisi")
        elif not nim.isdigit():
            errors.append("NIM harus berupa angka")
        
        kelas_valid = ['A', 'B', 'C', 'D', 'E', 'F']
        if not kelas:
            errors.append("Kelas harus dipilih")
        elif kelas not in kelas_valid:
            errors.append(f"Kelas harus salah satu dari: {', '.join(kelas_valid)}")
        
        if errors:
            return render_template('index.html', errors=errors, 
                                 nama=nama, nim=nim, kelas=kelas)
        else:

            hasil = {
                'nama': nama,
                'nim': nim,
                'kelas': kelas
            }
            return render_template('index.html', hasil=hasil, 
                                 nama=nama, nim=nim, kelas=kelas)
    

    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True, port=5000)