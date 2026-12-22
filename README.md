# pen-box-v1

<img width="360" height="360" alt="bef59def-9bee-41e9-80b8-61ad32cefb90" src="https://github.com/user-attachments/assets/2bb4a549-b953-44a9-bb29-6b758139157f" />


Pen Box


# 1. Clone repository

```bash
git clone https://github.com/Iankulani/pen-box-v1.git
cd pen-box-v1
```

# 2. Install dependencies

```bash
pip3 install -r requirements.txt
```

# 3. Verify installation
```bash
python3 requirements-check.py
```
# 4. Run tests
```bash
python3 test-commands.py --test
```
# 5. Run pen-Box-v1
```bah
python3 pen_box_v1.py --interactive
```
# Or analyze a specific IP
```bash
python3 pen_box_v1.py --analyze 8.8.8.8
```
# Or use Docker

 ```bash   
docker build -t pen-box-v1 .
docker run -it --rm --cap-add=NET_ADMIN --cap-add=NET_RAW pen-box-v1
```


# Star History
