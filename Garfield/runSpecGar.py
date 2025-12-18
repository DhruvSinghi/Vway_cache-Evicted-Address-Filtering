import os
import subprocess
import re
from concurrent.futures import ThreadPoolExecutor

def extract_args_filename(arg):
    """Extract -pc, -n, and -sat values from the argument string and return a filename part like _64_128_63."""
    pc_match = re.search(r'-pc\s+(\d+)', arg)
    n_match = re.search(r'-n\s+(\d+)', arg)
    sat_match = re.search(r'-sat\s+(\d+)', arg)
    
    if pc_match and n_match and sat_match:
        return f"_{pc_match.group(1)}_{n_match.group(1)}_{sat_match.group(1)}"
    else:
        return "_unknown"
    
# Define the SPEC environment variable
# Edit this to point to your SPEC Home Directory!!
spec_dir = os.getenv('SPEC11')
if not spec_dir:
    raise EnvironmentError("Environment variable $SPEC is not set.")

# Define the arguments for each benchmark
# Same here!!!
pin_root = os.getenv('PIN_ROOT11')
pin_tools = os.getenv('PIN_TOOLS11')

if not pin_root or not pin_tools:
    raise EnvironmentError("Environment variables $PIN_ROOT or $PIN_TOOLS are not set.")

disableASLR = 'setarch $(uname -m) -R'


# Arguments for the exec.sh script
arguments = [
    # f'"{disableASLR} {pin_root}/pin -t {pin_tools}/PCT/obj-intel64/stackCacheSingle.so -sc 256 -sb 64 -sa 1"',
    # f'"{disableASLR} {pin_root}/pin -t {pin_tools}/PCT/obj-intel64/stackCacheSingle.so -sc 256 -sb 64 -sa 4"',
    # f'"{disableASLR} {pin_root}/pin -t {pin_tools}/PCT/obj-intel64/stackCacheSingle.so -sc 512 -sb 64 -sa 1"',
    # f'"{disableASLR} {pin_root}/pin -t {pin_tools}/PCT/obj-intel64/stackCacheSingle.so -sc 512 -sb 64 -sa 8"',
    # f'"{disableASLR} {pin_root}/pin -t {pin_tools}/PCT/obj-intel64/stackCache.so -sc 512 -sb 128 -sa 1"',
    # f'"{disableASLR} {pin_root}/pin -t {pin_tools}/PCT/obj-intel64/stackCache.so -sc 512 -sb 128 -sa 4"',
    f'"{disableASLR} {pin_root}/pin -t {pin_tools}/Memory/obj-intel64/allcache_Base_LRU.so"',
    f'"{disableASLR} {pin_root}/pin -t {pin_tools}/Memory/obj-intel64/allcache_EAF_L3.so"'
]

# List of benchmarks to run
benchmarks = [
              '600.perlbench_s',
              '602.gcc_s',
              '603.bwaves_s',  #Chin
              '605.mcf_s',     #Chin
              '607.cactuBSSN_s',
              '619.lbm_s',     #Chin
              '623.xalancbmk_s',
              '625.x264_s',    #Chin
              '631.deepsjeng_s',
              '638.imagick_s',
              '641.leela_s',
              '644.nab_s',      #Chin
              '648.exchange2_s',#Chin
              '649.fotonik3d_s',#Chin
              '654.roms_s',
              '657.xz_s'        #Chin
              ]  # Replace with actual benchmark names

# benchmarks = ['623.xalancbmk_s']

# Function to run a benchmark
def run_benchmark(benchmark, arg):
    exe_path = os.path.join(spec_dir, benchmark, 'exe', 'exec.sh')
    if not os.path.isfile(exe_path):
        print(f"Error: exec.sh not found for {benchmark}")
        return
    try:
        # Construct the command
        # arg_suffix = extract_args_filename(arg)
        # benchmark_safe = benchmark.replace('.', '_')
        # output_filename = f"{benchmark_safe}{arg_suffix}.log"
        # output_path = os.path.join("logs", output_filename)
        # os.makedirs("logs", exist_ok=True)

        cmd = f"{exe_path} {arg}"
        print(f"Running: {cmd}")

        # Execute the command
        #with open(output_path, 'w') as f:
        subprocess.run(cmd, shell=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
    except subprocess.CalledProcessError as e:
        print(f"Error running {benchmark} with argument {arg}: {e}")

# Total commands to execute
total_commands = len(benchmarks) * len(arguments)

# Adjust max_workers to make use of 32 CPUs
max_workers = min(total_commands, 32)  # Up to 32 concurrent workers

# Use ThreadPoolExecutor for concurrent execution
with ThreadPoolExecutor(max_workers=max_workers) as executor:
    futures = []
    for benchmark in benchmarks:
        for arg in arguments:
            futures.append(executor.submit(run_benchmark, benchmark, arg))

    # Wait for all tasks to complete
    for future in futures:
        future.result()
