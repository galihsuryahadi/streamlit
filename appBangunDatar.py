import streamlit as st

#  halaman utama 
st.title('aplikasi perhitungan luas bangun datar')
st.header('ini buatan anak SI')

menu= st.sidebar.selectbox ('pilih aplikasi',{'luas segitiga','luas persegi', 'luas lingkaran'})

if menu == 'luas persegi':
    st.write('ini halaman untuk menghitung luas persegi :balloon:')
    st.image('https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRRrVgSlgMmZ5hNngS2_TA9cmehMTMDTd_B-g&s')
    def luaspersegi(a):
        return a*a
    sisi = st.number_input('silahkan masukkan luas sisi', min_value=0)

    if st.button('hitung'):
        luas = sisi * sisi
        st.write(f'luas persegi adalah {luas}')
        
elif menu == 'luas segitiga':
    st.write('ini halaman untuk menghitung luas segitiga')
    st.write('ini halaman untuk menghitung luas segitiga :balloon:')
    st.image('https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTPHZ4LVGPdHdo62vwih1Q9FbIuXfuWznYaYA&s')
    def luassegitiga(a):
        return a*a
    sisi = st.number_input('silahkan masukkan luas sisi', min_value=0)

    if st.button('hitung'):
        luas = sisi * sisi
        st.write(f'luas segitiga adalah {luas}')