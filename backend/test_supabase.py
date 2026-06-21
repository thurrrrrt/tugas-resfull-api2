from config import supabase

data = supabase.table("mahasiswa").select("*").execute()

print(data.data)