CUDA_VISIBLE_DEVICES=0 nohup python cross_subject.py --dataset_name seed --session 1 --trail 1 --ckd_pl_weight 0.1 --ckd_temperature 2.0 --ckd_t2s_weight 0.5 --ckd_s2t_weight 0.5 > 641.log 2>&1 & 
CUDA_VISIBLE_DEVICES=0 nohup python cross_subject.py --dataset_name seed --session 2 --trail 1 --ckd_pl_weight 0.1 --ckd_temperature 2.0 --ckd_t2s_weight 0.5 --ckd_s2t_weight 0.5 > 642.log 2>&1 & 
CUDA_VISIBLE_DEVICES=0 nohup python cross_subject.py --dataset_name seed --session 3 --trail 1 --ckd_pl_weight 0.1 --ckd_temperature 2.0 --ckd_t2s_weight 0.5 --ckd_s2t_weight 0.5 > 643.log 2>&1 & 


CUDA_VISIBLE_DEVICES=1 nohup python cross_subject.py --dataset_name seed --session 1 --trail 2 --ckd_pl_weight 0.1 --ckd_temperature 2.0 --ckd_t2s_weight 0.5 --ckd_s2t_weight 0 > 644.log 2>&1 & 
CUDA_VISIBLE_DEVICES=1 nohup python cross_subject.py --dataset_name seed --session 2 --trail 2 --ckd_pl_weight 0.1 --ckd_temperature 2.0 --ckd_t2s_weight 0.5 --ckd_s2t_weight 0 > 645.log 2>&1 & 
CUDA_VISIBLE_DEVICES=1 nohup python cross_subject.py --dataset_name seed --session 3 --trail 2 --ckd_pl_weight 0.1 --ckd_temperature 2.0 --ckd_t2s_weight 0.5 --ckd_s2t_weight 0 > 646.log 2>&1 & 



CUDA_VISIBLE_DEVICES=0 nohup python cross_subject.py --dataset_name seed --session 1 --trail 3 --ckd_pl_weight 0.1 --ckd_temperature 2.0 --ckd_t2s_weight 0 --ckd_s2t_weight 0.5 > 647.log 2>&1 & 
CUDA_VISIBLE_DEVICES=0 nohup python cross_subject.py --dataset_name seed --session 2 --trail 3 --ckd_pl_weight 0.1 --ckd_temperature 2.0 --ckd_t2s_weight 0 --ckd_s2t_weight 0.5 > 648.log 2>&1 & 
CUDA_VISIBLE_DEVICES=0 nohup python cross_subject.py --dataset_name seed --session 3 --trail 3 --ckd_pl_weight 0.1 --ckd_temperature 2.0 --ckd_t2s_weight 0 --ckd_s2t_weight 0.5 > 649.log 2>&1 & 


CUDA_VISIBLE_DEVICES=0 nohup python cross_subject.py --dataset_name seed --session 1 --trail 4 --ckd_pl_weight 0.1 --ckd_temperature 2.0 --ckd_t2s_weight 0.8 --ckd_s2t_weight 0.2 > 6410.log 2>&1 & 
CUDA_VISIBLE_DEVICES=0 nohup python cross_subject.py --dataset_name seed --session 2 --trail 4 --ckd_pl_weight 0.1 --ckd_temperature 2.0 --ckd_t2s_weight 0.8 --ckd_s2t_weight 0.2 > 6411.log 2>&1 & 
CUDA_VISIBLE_DEVICES=0 nohup python cross_subject.py --dataset_name seed --session 3 --trail 4 --ckd_pl_weight 0.1 --ckd_temperature 2.0 --ckd_t2s_weight 0.8 --ckd_s2t_weight 0.2 > 6412.log 2>&1 & 


CUDA_VISIBLE_DEVICES=0 nohup python cross_subject.py --dataset_name seed --session 1 --trail 5 --ckd_pl_weight 0.1 --ckd_temperature 2.0 --ckd_t2s_weight 0.9 --ckd_s2t_weight 0.1 > 6413.log 2>&1 & 
CUDA_VISIBLE_DEVICES=0 nohup python cross_subject.py --dataset_name seed --session 2 --trail 5 --ckd_pl_weight 0.1 --ckd_temperature 2.0 --ckd_t2s_weight 0.9 --ckd_s2t_weight 0.1 > 6414.log 2>&1 & 
CUDA_VISIBLE_DEVICES=0 nohup python cross_subject.py --dataset_name seed --session 3 --trail 5 --ckd_pl_weight 0.1 --ckd_temperature 2.0 --ckd_t2s_weight 0.9 --ckd_s2t_weight 0.1 > 6415.log 2>&1 & 

CUDA_VISIBLE_DEVICES=0 nohup python cross_subject.py --dataset_name seed --session 1 --trail 6 --ckd_pl_weight 0.1 --ckd_temperature 2.0 --ckd_t2s_weight 0.7 --ckd_s2t_weight 0.3 > 6416.log 2>&1 & 
CUDA_VISIBLE_DEVICES=0 nohup python cross_subject.py --dataset_name seed --session 2 --trail 6 --ckd_pl_weight 0.1 --ckd_temperature 2.0 --ckd_t2s_weight 0.7 --ckd_s2t_weight 0.3 > 6416.log 2>&1 & 
CUDA_VISIBLE_DEVICES=0 nohup python cross_subject.py --dataset_name seed --session 3 --trail 6 --ckd_pl_weight 0.1 --ckd_temperature 2.0 --ckd_t2s_weight 0.7 --ckd_s2t_weight 0.3 > 6416.log 2>&1 & 

CUDA_VISIBLE_DEVICES=0 nohup python cross_subject.py --dataset_name seed --session 1 --trail 7 --ckd_pl_weight 0.1 --ckd_temperature 2.0 --ckd_t2s_weight 0.6 --ckd_s2t_weight 0.4 > seed_session1_trail7.log 2>&1 &
CUDA_VISIBLE_DEVICES=0 nohup python cross_subject.py --dataset_name seed --session 2 --trail 7 --ckd_pl_weight 0.1 --ckd_temperature 2.0 --ckd_t2s_weight 0.6 --ckd_s2t_weight 0.4 > seed_session2_trail7.log 2>&1 &
CUDA_VISIBLE_DEVICES=0 nohup python cross_subject.py --dataset_name seed --session 3 --trail 7 --ckd_pl_weight 0.1 --ckd_temperature 2.0 --ckd_t2s_weight 0.6 --ckd_s2t_weight 0.4 > seed_session3_trail7.log 2>&1 &

CUDA_VISIBLE_DEVICES=0 nohup python cross_subject.py --dataset_name seed --session 1 --trail 8 --ckd_pl_weight 0.1 --ckd_temperature 2.0 --ckd_t2s_weight 0.1 --ckd_s2t_weight 0.9 > seed_session1_trail8.log 2>&1 &
CUDA_VISIBLE_DEVICES=0 nohup python cross_subject.py --dataset_name seed --session 2 --trail 8 --ckd_pl_weight 0.1 --ckd_temperature 2.0 --ckd_t2s_weight 0.1 --ckd_s2t_weight 0.9 > seed_session2_trail8.log 2>&1 &
CUDA_VISIBLE_DEVICES=0 nohup python cross_subject.py --dataset_name seed --session 3 --trail 8 --ckd_pl_weight 0.1 --ckd_temperature 2.0 --ckd_t2s_weight 0.1 --ckd_s2t_weight 0.9 > seed_session3_trail8.log 2>&1 &

CUDA_VISIBLE_DEVICES=0 nohup python cross_subject.py --dataset_name seed --session 1 --trail 9 --ckd_pl_weight 0.1 --ckd_temperature 2.0 --ckd_t2s_weight 1.0 --ckd_s2t_weight 0 > seed_session1_trail9.log 2>&1 &
CUDA_VISIBLE_DEVICES=0 nohup python cross_subject.py --dataset_name seed --session 2 --trail 9 --ckd_pl_weight 0.1 --ckd_temperature 2.0 --ckd_t2s_weight 1.0 --ckd_s2t_weight 0 > seed_session2_trail9.log 2>&1 &
CUDA_VISIBLE_DEVICES=0 nohup python cross_subject.py --dataset_name seed --session 3 --trail 9 --ckd_pl_weight 0.1 --ckd_temperature 2.0 --ckd_t2s_weight 1.0 --ckd_s2t_weight 0 > seed_session3_trail9.log 2>&1 &



CUDA_VISIBLE_DEVICES=0 nohup python cross_subject.py --dataset_name seed --session 1 --trail 10 --ckd_pl_weight 0.1 --ckd_temperature 2.0 --ckd_t2s_weight 0 --ckd_s2t_weight 1.0 > seed_session1_trail10.log 2>&1 &
CUDA_VISIBLE_DEVICES=0 nohup python cross_subject.py --dataset_name seed --session 2 --trail 10 --ckd_pl_weight 0.1 --ckd_temperature 2.0 --ckd_t2s_weight 0 --ckd_s2t_weight 1.0 > seed_session2_trail10.log 2>&1 &
CUDA_VISIBLE_DEVICES=0 nohup python cross_subject.py --dataset_name seed --session 3 --trail 10 --ckd_pl_weight 0.1 --ckd_temperature 2.0 --ckd_t2s_weight 0 --ckd_s2t_weight 1.0 > seed_session3_trail10.log 2>&1 &


CUDA_VISIBLE_DEVICES=0 nohup python cross_dataset.py --source_dataset seed4 --target_dataset seed --ckd_pl_weight 0.1 --ckd_temperature 2.0 --ckd_t2s_weight 0.87 --ckd_s2t_weight 0.13 > 6101.log 2>&1 &

CUDA_VISIBLE_DEVICES=1 nohup python cross_dataset.py --source_dataset seed3 --target_dataset seed4 --ckd_pl_weight 0.1 --ckd_temperature 2.0 --ckd_t2s_weight 0.87 --ckd_s2t_weight 0.13 > 6102.log 2>&1 &



CUDA_VISIBLE_DEVICES=0 nohup python cross_subject.py --dataset_name seed --session 2 --trail 7254 --saved_model True --ckd_pl_weight 0.1  --ckd_temperature 2.0 --ckd_t2s_weight 0.1 --ckd_s2t_weight 0.9 > seed_session2_trail7254.log 2>&1 &




CUDA_VISIBLE_DEVICES=0 nohup python cross_subject.py --dataset_name seed --session 2 --trail 1271 --saved_model True --ckd_pl_weight 0.1  --ckd_temperature 2.0 --ckd_t2s_weight 0.1 --ckd_s2t_weight 0.9 > seed_session2_trail1271.log 2>&1 &