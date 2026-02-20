-- Supabase Table Setup SQL
-- Run this in your Supabase SQL Editor to create the required table

-- Create the github_profiles table
CREATE TABLE IF NOT EXISTS github_profiles (
    id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
    username TEXT UNIQUE NOT NULL,
    name TEXT,
    bio TEXT,
    followers_count INTEGER,
    following_count INTEGER,
    repositories_count INTEGER,
    scraped_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Enable Row Level Security (optional)
ALTER TABLE github_profiles ENABLE ROW LEVEL SECURITY;

-- Create policy to allow public read access (optional)
CREATE POLICY "Allow public read access" ON github_profiles
    FOR SELECT USING (true);

-- Create policy to allow authenticated users to insert/update (optional)
CREATE POLICY "Allow authenticated insert" ON github_profiles
    FOR INSERT WITH CHECK (true);

CREATE POLICY "Allow authenticated update" ON github_profiles
    FOR UPDATE USING (true);
